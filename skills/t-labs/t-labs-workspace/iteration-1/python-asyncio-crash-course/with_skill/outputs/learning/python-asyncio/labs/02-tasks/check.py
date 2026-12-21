"""Check for Lab 02. Usage: python3 check.py [folder]   (default: this folder)"""
import asyncio
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import Checker, load_module, run_timed, show, target_folder  # noqa: E402
from fakes import FakeAsyncService  # noqa: E402

folder = target_folder(HERE)
m = load_module(folder, "tasks.py")
c = Checker("Lab 02: tasks", folder)


def fetch_two_value():
    svc = FakeAsyncService(default_delay=0.2)
    got = asyncio.run(m.fetch_two(svc.fetch, "a", "b"))
    want = ("data:a", "data:b")
    return tuple(got) == want if isinstance(got, (tuple, list)) else False, repr(want), show(got)


def fetch_two_concurrent():
    svc = FakeAsyncService(default_delay=0.2)
    _, elapsed = run_timed(m.fetch_two(svc.fetch, "a", "b"))
    return elapsed < 0.3, "~0.20 s total (both fetches overlap)", f"{elapsed:.2f} s"


def fetch_two_overlap():
    svc = FakeAsyncService(delays={"a": 0.2, "b": 0.1})
    asyncio.run(m.fetch_two(svc.fetch, "a", "b"))
    # b is faster, so if both really run at once, b finishes first
    return svc.finished == ["b", "a"], "finish order ['b', 'a'] (b is faster and runs alongside a)", repr(svc.finished)


def background_registered():
    svc = FakeAsyncService(default_delay=0.1)
    registry = set()
    seen = {}

    async def scenario():
        task = await m.start_background(svc.fetch("bg"), registry)
        seen["is_task"] = isinstance(task, asyncio.Task)
        seen["in_registry_while_running"] = task in registry
        seen["done_immediately"] = task.done()
        await task
        await asyncio.sleep(0)  # give done-callbacks a turn
        seen["in_registry_after"] = task in registry
        seen["result"] = task.result()

    asyncio.run(scenario())
    want = {"is_task": True, "in_registry_while_running": True, "done_immediately": False,
            "in_registry_after": False, "result": "data:bg"}
    return seen == want, repr(want), repr(seen)


def background_runs_unawaited():
    svc = FakeAsyncService(default_delay=0.05)
    registry = set()

    async def scenario():
        await m.start_background(svc.fetch("bg"), registry)
        await asyncio.sleep(0.15)  # never await the task itself

    asyncio.run(scenario())
    return svc.finished == ["bg"], "the task runs to completion without being awaited", f"finished: {svc.finished!r}"


c.case("fetch_two returns both results in argument order", fetch_two_value)
c.case("fetch_two runs the fetches concurrently (timing)", fetch_two_concurrent)
c.case("fetch_two: the faster fetch finishes first", fetch_two_overlap)
c.case("start_background returns a Task kept in registry until done", background_registered)
c.case("start_background's task runs even if nobody awaits it", background_runs_unawaited)
c.finish()
