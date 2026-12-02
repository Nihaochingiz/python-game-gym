"""Пересобрать материалы из course/*.txt после редактирования программы."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
SUPPORT = """import asyncio
from contextlib import closing, redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory


def fixture(text, action):
    with TemporaryDirectory() as directory:
        path = Path(directory) / "game.txt"
        path.write_text(text, encoding="utf-8")
        return action(path)


def exact(test, actual, expected):
    test.assertIs(type(actual), type(expected))
    test.assertEqual(actual, expected)


def database(sql, action):
    with closing(sqlite3.connect(":memory:")) as db:
        db.executescript(sql)
        return action(db)


def after_error(action, inspect):
    try:
        action()
    except ValueError:
        return inspect()
    raise AssertionError("Ожидался ValueError")


def capture(main, argv):
    output, errors = StringIO(), StringIO()
    with redirect_stdout(output), redirect_stderr(errors):
        code = main(argv)
    return code, output.getvalue(), errors.getvalue()


def run_roster(load, ids, rendezvous=False):
    async def scenario():
        ready = asyncio.Event()
        started = 0

        async def fetch(player):
            nonlocal started
            started += 1
            if started == len(ids):
                ready.set()
            if rendezvous:
                await asyncio.wait_for(ready.wait(), timeout=0.5)
            if player < 0:
                raise ValueError("invalid player")
            return f"p{player}"

        return await load(fetch, ids)

    return asyncio.run(scenario())
"""


def write(path, content):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8", newline="\n")


def build():
    modules = []
    tasks = []
    references = {}
    write("checks/support.py", SUPPORT)
    for module, source in enumerate(sorted((ROOT / "course").glob("[0-9][0-9].txt")), 1):
        lesson, *entries = source.read_text(encoding="utf-8").strip().split("\n@@\n")
        title = lesson.splitlines()[0].removeprefix("# ")
        modules.append(title)
        write(f"lessons/{module:02}.md", lesson + "\n")
        assert len(entries) == 10, source
        for entry in entries:
            game, name, signature, spec, hint, reference, *cases = entry.strip().splitlines()
            task = len(tasks) + 1
            number = f"{task:03}"
            tasks.append(dict(id=task, title=name, game=game, module=module))
            signatures = signature.split(" / ")
            scaffold = []
            for item in signatures:
                code = item.lstrip(">")
                depth = len(item) - len(code)
                scaffold.append("    " * depth + code)
                if code.startswith(("def ", "async def ")):
                    scaffold.append("    " * (depth + 1) + "raise NotImplementedError")
            interface = "\n".join(line.replace("raise NotImplementedError", "...") for line in scaffold)
            tests = ["import unittest", "from solution import *",
                     "from support import after_error, capture, database, exact, fixture, run_roster", "",
                     "", "class Behavior(unittest.TestCase):"]
            examples = []
            assert len(cases) >= 3, number
            for index, case in enumerate(cases, 1):
                expression, expected = case.split(" => ", 1)
                tests.append(f"    def test_{index:02}(self):")
                if expected.startswith("raises "):
                    error = expected.removeprefix("raises ")
                    tests.extend([f"        with self.assertRaises({error}):", f"            {expression}", ""])
                    example = f"{expression}  # вызывает {error}"
                else:
                    tests.extend([f"        exact(self, {expression}, {expected})", ""])
                    example = f"{expression}  # → {expected}"
                if index <= 2:
                    examples.append(example)
            example_text = "\n".join(examples)
            if any(example.startswith("fixture(") for example in examples):
                example_text = "# fixture(text, action) записывает text во временный файл и передаёт Path в action.\n" + example_text
            if any(example.startswith("run_roster(") for example in examples):
                example_text = "# run_roster вызывает корутину с тестовым fetch, который возвращает строку p{id}.\n" + example_text
            if any(example.startswith("capture(") for example in examples):
                example_text = "# capture возвращает (код выхода, stdout, stderr).\n" + example_text
            write(f"tasks/{number}.md", f"""# {number}. {name}

**Игра** · {game}

**Тема** · [{title}](../lessons/{module:02}.md)

## Условие

{spec}

## Интерфейс

Заполните заготовку `solutions/{number}.py`.

```python
{interface}
```

## Примеры ожидаемого поведения

```python
{example_text}
```

<details>
<summary>Подсказка</summary>

{hint}

</details>
""")
            write(f"tasks/{number}.py.txt", "\n".join(scaffold) + "\n")
            write(f"checks/test_{number}.py", "\n".join(tests).rstrip("\n") + "\n")
            references[number] = reference.replace("↵", "\n") + "\n"
    assert tasks, "Добавьте хотя бы один учебный модуль"
    write("curriculum.json", json.dumps(dict(modules=modules, tasks=tasks), ensure_ascii=False, indent=2) + "\n")
    write("references.json", json.dumps(references, ensure_ascii=False, indent=2) + "\n")
    catalog = ["# Каталог задач", ""]
    for number, name in enumerate(modules, 1):
        catalog.extend([f"## {number}. [{name}](lessons/{number:02}.md)", ""])
        for task in tasks:
            if task["module"] == number:
                task_id = f"{task['id']:03}"
                catalog.append(f"- [{task_id}. {task['title']}](tasks/{task_id}.md) · {task['game']}")
        catalog.append("")
    write("CATALOG.md", "\n".join(catalog).rstrip("\n") + "\n")


if __name__ == "__main__":
    build()
