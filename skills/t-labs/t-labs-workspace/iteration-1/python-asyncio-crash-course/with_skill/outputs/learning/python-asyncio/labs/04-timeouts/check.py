"""Check for Lab 04. Usage: python3 check.py [folder]   (default: this folder)"""
import asyncio
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import Checker, load_module, run_timed, show, target_folder  # noqa: E402
from fakes import FakeAsyncService  # noqa: E402

folder = target_folder(HERE)
m = load_module(folder, "deadline.py")
c = Checker("Lab 04: timeouts and cancellation", folder)


def escaped(exc, want):
    return False, want, f"raised {type(exc).__name__}: {exc!r}  <- it escaped your function"


def timeout_fast():
    svc = FakeAsyncService(default_delay=0.05)
    try:
        got = asyncio.run(m.fetch_with_timeout(svc.fetch, "k", 0.3, "fallback"))
    except NotImplementedError:
        raise
    except Exception as exc:
        return escaped(exc, "'data:k'")
    return got == "data:k", "'data:k'", show(got)


def timeout_slow():
    svc = FakeAsyncService(default_delay=1.0)
    want = "'fallback' after ~0.10 s, and the slow fetch cancelled"
    try:
        got, elapsed = run_timed(m.fetch_with_timeout(svc.fetch, "k", 0.1, "fallback"))
    except NotImplementedError:
        raise
    except Exception as exc:
        return escaped(exc, want)
    ok = got == "fallback" and elapsed < 0.25 and svc.cancelled == ["k"]
    return ok, want, f"{show(got)} after {elapsed:.2f} s, cancelled={svc.cancelled!r}"


def within_ok():
    svc = FakeAsyncService(delays={"a": 0.1, "b": 0.05})
    want = "['data:a', 'data:b'] in ~0.10 s"
    try:
        got, elapsed = run_timed(m.fetch_all_within(svc.fetch, ["a", "b"], 0.3))
    except NotImplementedError:
        raise
    except Exception as exc:
        return escaped(exc, want)
    ok = isinstance(got, (list, tuple)) and list(got) == ["data:a", "data:b"] and elapsed < 0.2
    return ok, want, f"{show(got)} in {elapsed:.2f} s"


def within_deadline():
    svc = FakeAsyncService(delays={"a": 0.05, "b": 1.0, "c": 1.0})
    want = "None after ~0.15 s, with b and c cancelled"
    try:
        got, elapsed = run_timed(m.fetch_all_within(svc.fetch, ["a", "b", "c"], 0.15))
    except NotImplementedError:
        raise
    except Exception as exc:
        return escaped(exc, want)
    ok = got is None and elapsed < 0.3 and sorted(svc.cancelled) == ["b", "c"]
    return ok, want, f"{show(got)} after {elapsed:.2f} s, cancelled={sorted(svc.cancelled)!r}"


def guarded_normal():
    released = []

    async def work():
        await asyncio.sleep(0.01)
        return 42

    got = asyncio.run(m.guarded(work, lambda: released.append(1)))
    return (got == 42 and released == [1]), "returns 42, release() called once", \
        f"returned {show(got)}, release() called {len(released)} time(s)"


def guarded_error():
    released = []

    async def work():
        await asyncio.sleep(0.01)
        raise KeyError("boom")

    try:
        asyncio.run(m.guarded(work, lambda: released.append(1)))
        raised = "nothing"
    except KeyError:
        raised = "KeyError"
    except NotImplementedError:
        raise
    except Exception as exc:
        raised = type(exc).__name__
    ok = raised == "KeyError" and released == [1]
    return ok, "KeyError propagates, release() called once", f"raised {raised}, release() called {len(released)} time(s)"


def guarded_cancelled():
    released = []
    seen = {}

    async def work():
        await asyncio.sleep(1.0)
        return "should not get here"

    async def scenario():
        task = asyncio.create_task(m.guarded(work, lambda: released.append(1)))
        await asyncio.sleep(0.05)
        task.cancel()
        try:
            seen["result"] = repr(await task)
        except asyncio.CancelledError:
            seen["result"] = "CancelledError"
        seen["task.cancelled()"] = task.cancelled()

    asyncio.run(scenario())
    seen["release calls"] = len(released)
    want = {"result": "CancelledError", "task.cancelled()": True, "release calls": 1}
    return seen == want, repr(want), repr(seen)


c.case("fetch_with_timeout returns the value when fast enough", timeout_fast)
c.case("fetch_with_timeout returns default on timeout and cancels the fetch", timeout_slow)
c.case("fetch_all_within returns ordered results inside the deadline", within_ok)
c.case("fetch_all_within returns None and cancels the stragglers on timeout", within_deadline)
c.case("guarded returns the result and releases", guarded_normal)
c.case("guarded releases when work raises, and re-raises", guarded_error)
c.case("guarded releases on cancellation and stays cancelled", guarded_cancelled)
c.finish()
