"""Check for Lab 01. Usage: python3 check.py [folder]   (default: this folder)"""
import asyncio
import inspect
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import Checker, load_module, run_timed, show, target_folder  # noqa: E402
from fakes import FakeAsyncService  # noqa: E402

folder = target_folder(HERE)
m = load_module(folder, "coros.py")
c = Checker("Lab 01: coroutines", folder)


def greet_is_async():
    ok = inspect.iscoroutinefunction(m.greet)
    return ok, "greet is defined with `async def`", "async def" if ok else "plain def"


def greet_value():
    got, elapsed = run_timed(m.greet("ada"))
    return got == "hello, ada", "'hello, ada'", show(got)


def greet_waits():
    _, elapsed = run_timed(m.greet("ada"))
    return elapsed >= 0.04, "takes ~0.05 s (it awaits asyncio.sleep(0.05))", f"took {elapsed:.3f} s"


def load_profile_value():
    svc = FakeAsyncService(default_delay=0.05)
    got = asyncio.run(m.load_profile(svc.fetch, 7))
    want = {"user": "data:user:7", "orders": "data:orders:7"}
    return got == want, repr(want), show(got)


def load_profile_order():
    svc = FakeAsyncService(default_delay=0.05)
    asyncio.run(m.load_profile(svc.fetch, 7))
    want = ["user:7", "orders:7"]
    return svc.finished == want, f"fetch finished for {want} in that order", repr(svc.finished)


def profile_view_sync():
    svc = FakeAsyncService(default_delay=0.05)
    if inspect.iscoroutinefunction(m.profile_view):
        return False, "profile_view is a plain `def` (it is the sync boundary)", "async def"
    got = m.profile_view(svc.fetch, 3)
    want = {"user": "data:user:3", "orders": "data:orders:3"}
    return got == want, f"{want!r} returned to sync code", show(got)


c.case("greet is a coroutine function", greet_is_async)
c.case("asyncio.run(greet('ada')) returns the greeting", greet_value)
c.case("greet awaits a non-blocking sleep", greet_waits)
c.case("load_profile awaits both fetches and returns their results", load_profile_value)
c.case("load_profile fetches user, then orders", load_profile_order)
c.case("profile_view runs the coroutine from sync code", profile_view_sync)
c.finish()
