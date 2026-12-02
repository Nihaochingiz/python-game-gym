"""Локальный HTTP-интерфейс к задачам и базе прогресса."""

from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from secrets import token_urlsafe
import socket
from threading import Lock
from urllib.parse import urlsplit

from runner import MAX_REQUEST, MAX_SOURCE, SOCKET
from study import CURRICULUM, ROOT, TASKS, connect, passed_tasks, record_attempt


PORT = 8076
ASSETS = {
    "/": ("index.html", "text/html"),
    "/app.js": ("app.js", "text/javascript"),
    "/editor.bundle.js": ("editor.bundle.js", "text/javascript"),
    "/styles.css": ("styles.css", "text/css"),
}
CHECK_LOCK = Lock()


def is_short_id(text, max_digits=3):
    return 0 < len(text) <= max_digits and text.isascii() and text.isdecimal()


def run_tests(task, source):
    with socket.socket(socket.AF_UNIX) as runner:
        runner.settimeout(12)
        runner.connect(SOCKET)
        runner.sendall(json.dumps({"task": task, "source": source}, ensure_ascii=False).encode() + b"\n")
        with runner.makefile("rb") as stream:
            response = json.loads(stream.readline(MAX_REQUEST + 1))
    if "error" in response:
        raise OSError(response["error"])
    return response


def task_page(db, task):
    draft = db.execute("SELECT source FROM web_drafts WHERE task = ?", (task,)).fetchone()
    latest = db.execute("SELECT * FROM attempts WHERE task = ? ORDER BY id DESC LIMIT 1", (task,)).fetchone()
    history = db.execute(
        "SELECT id, submitted_at, passed FROM attempts WHERE task = ? ORDER BY id DESC LIMIT 50", (task,),
    )
    starter = (ROOT / "tasks" / f"{task:03}.py.txt").read_text(encoding="utf-8")
    saved = draft or latest
    return {
        **TASKS[task],
        "markdown": (ROOT / "tasks" / f"{task:03}.md").read_text(encoding="utf-8"),
        "source": saved["source"] if saved is not None else starter,
        "latest": dict(latest) if latest is not None else None,
        "draft": draft is not None,
        "history": list(map(dict, history)),
    }


class Handler(BaseHTTPRequestHandler):
    def respond(self, status, content, mime, style_nonce=None):
        self.send_response(status)
        self.send_header("Content-Type", f"{mime}; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        policy = "default-src 'self'; frame-ancestors 'none'; base-uri 'none'"
        if style_nonce:
            policy += f"; style-src 'self' 'nonce-{style_nonce}'"
        self.send_header("Content-Security-Policy", policy)
        self.end_headers()
        self.wfile.write(content)

    def json(self, status, value):
        self.respond(status, json.dumps(value, ensure_ascii=False).encode(), "application/json")

    def error(self, status, message):
        self.json(status, {"error": message})

    def valid_host(self):
        return self.headers.get("Host") in {f"localhost:{PORT}", f"127.0.0.1:{PORT}"}

    def do_GET(self):
        if not self.valid_host():
            return self.error(403, "Откройте тренажёр по локальному адресу.")
        path = urlsplit(self.path).path
        if path in ASSETS:
            name, mime = ASSETS[path]
            content = (ROOT / "frontend" / name).read_bytes()
            nonce = token_urlsafe(18) if path == "/" else None
            if nonce:
                content = content.replace(b"__STYLE_NONCE__", nonce.encode())
            return self.respond(200, content, mime, nonce)
        route = path.strip("/").split("/")
        if len(route) == 3 and route[:2] == ["api", "lessons"] and is_short_id(route[2]):
            number = int(route[2])
            if 1 <= number <= len(CURRICULUM["modules"]):
                markdown = (ROOT / "lessons" / f"{number:02}.md").read_text(encoding="utf-8")
                return self.json(200, {"markdown": markdown})
        with closing(connect()) as db:
            if path == "/api/catalog":
                return self.json(200, {**CURRICULUM, "passed": sorted(passed_tasks(db))})
            if len(route) in (3, 5) and route[:2] == ["api", "tasks"] and is_short_id(route[2]):
                task = int(route[2])
                if task in TASKS and len(route) == 3:
                    return self.json(200, task_page(db, task))
                if task in TASKS and len(route) == 5 and route[3] == "attempts" and is_short_id(route[4], 18):
                    row = db.execute(
                        "SELECT * FROM attempts WHERE task = ? AND id = ?", (task, int(route[4])),
                    ).fetchone()
                    if row is not None:
                        return self.json(200, dict(row))
        return self.error(404, "Страница не найдена.")

    def do_POST(self):
        origin = self.headers.get("Origin")
        if not self.valid_host() or origin not in (None, f"http://{self.headers.get('Host')}"):
            return self.error(403, "Запрос доступен только из локального тренажёра.")
        route = urlsplit(self.path).path.strip("/").split("/")
        if len(route) != 4 or route[:2] != ["api", "tasks"] or not is_short_id(route[2]):
            return self.error(404, "Действие не найдено.")
        task, action = int(route[2]), route[3]
        if task not in TASKS or action not in ("draft", "check"):
            return self.error(404, "Действие не найдено.")
        if self.headers.get_content_type() != "application/json":
            return self.error(415, "Ожидается JSON.")
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= MAX_REQUEST:
                return self.error(413, "Слишком большой запрос.")
            self.connection.settimeout(5)
            source = json.loads(self.rfile.read(size))["source"]
            if not isinstance(source, str):
                raise ValueError
            if len(source.encode()) > MAX_SOURCE:
                return self.error(413, "Код превышает 48 КБ.")
        except (ValueError, KeyError, TypeError, OSError):
            return self.error(400, "Не удалось прочитать код решения.")
        if action == "draft":
            with closing(connect()) as db, db:
                db.execute(
                    "INSERT INTO web_drafts VALUES (?, ?) ON CONFLICT(task) DO UPDATE SET source = excluded.source",
                    (task, source),
                )
            return self.json(200, {"saved": True})
        if not CHECK_LOCK.acquire(blocking=False):
            return self.error(429, "Уже выполняется проверка. Повторите после её окончания.")
        try:
            result = run_tests(task, source)
        except (OSError, ValueError):
            return self.error(503, "Контейнер проверки недоступен. Черновик можно сохранить.")
        finally:
            CHECK_LOCK.release()
        with closing(connect()) as db:
            attempt_id = record_attempt(db, task, source, result["passed"], result["output"])
            attempt = db.execute("SELECT * FROM attempts WHERE id = ?", (attempt_id,)).fetchone()
        return self.json(200, dict(attempt))


if __name__ == "__main__":
    with closing(connect()) as db, db:
        db.execute("CREATE TABLE IF NOT EXISTS web_drafts (task INTEGER PRIMARY KEY, source TEXT NOT NULL)")
    print(f"Python Game Gym · http://localhost:{PORT}", flush=True)
    with ThreadingHTTPServer(("", PORT), Handler) as server:
        server.serve_forever()
