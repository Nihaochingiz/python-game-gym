"""Локальный тренажёр Python с автопроверкой и журналом попыток."""

import argparse
from contextlib import closing
import json
import os
from pathlib import Path
import signal
import sqlite3
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent
CURRICULUM = json.loads((ROOT / "curriculum.json").read_text(encoding="utf-8"))
TASKS = {task["id"]: task for task in CURRICULUM["tasks"]}
DB = Path(os.environ.get("GYM_DB", ROOT / ".study" / "progress.sqlite3"))


def connect():
    DB.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(DB, timeout=15)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS attempts (
        id INTEGER PRIMARY KEY,
        task INTEGER NOT NULL,
        submitted_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
        source TEXT NOT NULL,
        passed INTEGER NOT NULL,
        output TEXT NOT NULL
    )""")
    db.execute("""CREATE INDEX IF NOT EXISTS attempts_task ON attempts(task, id)""")
    db.execute("""CREATE TABLE IF NOT EXISTS reference_answers (
        task INTEGER PRIMARY KEY,
        source TEXT NOT NULL
    )""")
    if db.execute("SELECT COUNT(*) FROM reference_answers").fetchone()[0] != len(TASKS):
        references = json.loads((ROOT / "references.json").read_text(encoding="utf-8"))
        with db:
            db.executemany("INSERT OR IGNORE INTO reference_answers VALUES (?, ?)", references.items())
    return db


def solution_path(task):
    return ROOT / "solutions" / f"{task:03}.py"


def check(task, source):
    with tempfile.TemporaryDirectory(prefix="python-game-gym-") as directory:
        work = Path(directory)
        (work / "solution.py").write_text(source, encoding="utf-8")
        for name in ("support.py", f"test_{task:03}.py"):
            (work / name).write_bytes((ROOT / "checks" / name).read_bytes())
        env = os.environ.copy()
        env.pop("PYTHONPATH", None)
        env.pop("GYM_DB", None)
        result_file = work / "output.txt"
        with result_file.open("wb") as stream:
            with subprocess.Popen(
                    [sys.executable, "-X", "utf8", "-m", "unittest", "-v"],
                    cwd=work, env=env, stdin=subprocess.DEVNULL,
                    stdout=stream, stderr=subprocess.STDOUT,
                    start_new_session=os.name == "posix",
            ) as process:
                try:
                    passed = process.wait(timeout=8) == 0
                    message = ""
                except subprocess.TimeoutExpired:
                    process.kill()
                    passed = False
                    message = "\nПревышено время проверки (8 секунд).\n"
                finally:
                    if os.name == "posix":
                        try:
                            os.killpg(process.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
        with result_file.open("rb") as stream:
            output = stream.read(32001)
        if len(output) > 32000:
            output = output[:32000] + b"\n[... output truncated ...]\n"
        return passed, output.decode("utf-8", errors="replace") + message


def get_task(raw):
    message = f"укажите номер задачи от 1 до {len(TASKS)}"
    try:
        task = int(raw)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(message) from exc
    if task not in TASKS:
        raise argparse.ArgumentTypeError(message)
    return task


def get_module(raw):
    total = len(CURRICULUM["modules"])
    if raw not in {str(number) for number in range(1, total + 1)}:
        raise argparse.ArgumentTypeError(f"укажите номер модуля от 1 до {total}")
    return int(raw)


def passed_tasks(db):
    return {row[0] for row in db.execute("SELECT DISTINCT task FROM attempts WHERE passed = 1")}


def create_solution(task):
    path = solution_path(task)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("x", encoding="utf-8") as file:
            file.write((ROOT / "tasks" / f"{task:03}.py.txt").read_text(encoding="utf-8"))
        print(f"Создан файл {path.relative_to(ROOT)}")
    except FileExistsError:
        print(f"Откройте {path.relative_to(ROOT)}")


def submit(db, task):
    path = solution_path(task)
    if not path.exists():
        create_solution(task)
        print("Заполните заготовку и повторите проверку.")
        return 2
    source = path.read_text(encoding="utf-8-sig")
    passed, output = check(task, source)
    attempt = record_attempt(db, task, source, passed, output)
    print(output, end="" if output.endswith("\n") else "\n")
    print(f"Попытка №{attempt} сохранена. {'Задача решена.' if passed else 'Есть ошибки.'}")
    return 0 if passed else 1


def record_attempt(db, task, source, passed, output):
    with db:
        cursor = db.execute(
            "INSERT INTO attempts(task, source, passed, output) VALUES (?, ?, ?, ?)",
            (task, source, passed, output),
        )
    return cursor.lastrowid


def show_catalog(db, module=None):
    passed = passed_tasks(db)
    for number, name in enumerate(CURRICULUM["modules"], 1):
        if module is not None and number != module:
            continue
        print(f"\n{number}. {name}")
        for task in TASKS.values():
            if task["module"] == number:
                mark = "x" if task["id"] in passed else " "
                print(f"[{mark}] {task['id']:03}  {task['game']} — {task['title']}")


def show_progress(db):
    passed = passed_tasks(db)
    count = db.execute("SELECT count(*) FROM attempts").fetchone()[0]
    print(f"Решено {len(passed)}/{len(TASKS)}. Попыток: {count}.")
    for number, name in enumerate(CURRICULUM["modules"], 1):
        module_tasks = [task["id"] for task in TASKS.values() if task["module"] == number]
        done = sum(task in passed for task in module_tasks)
        print(f"{done:2}/{len(module_tasks)}  {name}")


def show_history(db, task):
    rows = db.execute(
        "SELECT id, submitted_at, passed FROM attempts WHERE task = ? ORDER BY id DESC", (task,),
    )
    for row in rows:
        status = "решено" if row["passed"] else "ошибка"
        print(f"№{row['id']}  {row['submitted_at']}  {status}")


def parser_for_commands():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="action")
    commands.add_parser("menu", help="интерактивное меню")
    commands.add_parser("progress", help="прогресс по модулям")
    commands.add_parser("next", help="открыть первую нерешённую задачу")
    catalog = commands.add_parser("list", help="каталог задач")
    catalog.add_argument("module", type=get_module, nargs="?")
    lesson = commands.add_parser("lesson", help="теория по модулю")
    lesson.add_argument("module", type=get_module)
    for action, description in (
        ("show", "условие задачи"), ("start", "создать заготовку решения"),
        ("check", "проверить решение и сохранить попытку"), ("history", "история попыток"),
        ("answer", "показать эталонное решение"),
    ):
        command = commands.add_parser(action, help=description)
        command.add_argument("task", type=get_task)
    attempt = commands.add_parser("attempt", help="показать сохранённую попытку")
    attempt.add_argument("id", type=int)
    return parser


def dispatch(db, args):
    if args.action == "list":
        show_catalog(db, args.module)
    elif args.action == "progress":
        show_progress(db)
    elif args.action == "lesson":
        print((ROOT / "lessons" / f"{args.module:02}.md").read_text(encoding="utf-8"))
    elif args.action == "next":
        passed = passed_tasks(db)
        task = next((task for task in TASKS if task not in passed), None)
        if task is None:
            print("Все задачи решены.")
        else:
            print((ROOT / "tasks" / f"{task:03}.md").read_text(encoding="utf-8"))
            create_solution(task)
    elif args.action == "show":
        print((ROOT / "tasks" / f"{args.task:03}.md").read_text(encoding="utf-8"))
    elif args.action == "start":
        create_solution(args.task)
    elif args.action == "check":
        return submit(db, args.task)
    elif args.action == "history":
        show_history(db, args.task)
    elif args.action == "answer":
        row = db.execute("SELECT source FROM reference_answers WHERE task = ?", (args.task,)).fetchone()
        print(row["source"], end="")
    elif args.action == "attempt":
        row = db.execute("SELECT * FROM attempts WHERE id = ?", (args.id,)).fetchone()
        if row is None:
            print("Попытка не найдена.", file=sys.stderr)
            return 2
        print(f"Задача {row['task']:03} · {row['submitted_at']}\n")
        print(row["source"])
        print(row["output"])
    return 0


def main():
    parser = parser_for_commands()
    args = parser.parse_args()
    with closing(connect()) as db:
        if args.action not in (None, "menu"):
            return dispatch(db, args)
        print("Python Game Gym · list, lesson 1, next, show 1, start 1, check 1, progress, history 1, attempt 1, answer 1, exit")
        while True:
            try:
                command = input("gym> ").split()
            except (EOFError, KeyboardInterrupt):
                print()
                return 0
            if command == ["exit"]:
                return 0
            if command and command != ["menu"]:
                try:
                    dispatch(db, parser.parse_args(command))
                except SystemExit:
                    pass


if __name__ == "__main__":
    raise SystemExit(main())
