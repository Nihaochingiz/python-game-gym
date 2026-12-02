"""Исполняет тесты в отдельном контейнере без сети и доступа к базе."""

import json
from pathlib import Path
from socketserver import StreamRequestHandler, UnixStreamServer

from study import TASKS, check


SOCKET = "/exchange/runner.sock"
MAX_REQUEST = 256 * 1024
MAX_SOURCE = 48_000


class CheckRequest(StreamRequestHandler):
    def handle(self):
        self.request.settimeout(4)
        try:
            data = json.loads(self.rfile.readline(MAX_REQUEST + 1))
            task, source = data["task"], data["source"]
            if task not in TASKS or not isinstance(source, str) or len(source.encode()) > MAX_SOURCE:
                raise ValueError("Invalid submission")
            passed, output = check(task, source)
            response = {"passed": passed, "output": output}
        except (OSError, ValueError, TypeError, KeyError):
            response = {"error": "Контейнер проверки не смог выполнить запрос."}
        try:
            self.wfile.write(json.dumps(response, ensure_ascii=False).encode() + b"\n")
        except OSError:
            pass


if __name__ == "__main__":
    Path(SOCKET).unlink(missing_ok=True)
    with UnixStreamServer(SOCKET, CheckRequest) as server:
        server.serve_forever()
