import asyncio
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
