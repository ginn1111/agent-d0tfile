"""Self-check for lab 4. Usage: python3 labs/lab04_timeouts/check.py [--solution] [-v]"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _harness import Checker, Timer, load_target  # noqa: E402

mod = load_target(__file__)
c = Checker()


def service(delay, value, log=None, name=None):
    """Factory for a fake service call; logs 'name cancelled' if cancelled."""
    async def call():
        try:
            await asyncio.sleep(delay)
            return value
        except asyncio.CancelledError:
            if log is not None:
                log.append(f"{name} cancelled")
            raise
    return call


@c.case("1a. fetch_with_timeout: fast call returns its value")
async def _():
    assert await mod.fetch_with_timeout(service(0.02, "ok"), 0.2) == "ok"


@c.case("1b. fetch_with_timeout: slow call -> None, promptly, and the call is cancelled")
async def _():
    log = []
    with Timer() as t:
        r = await mod.fetch_with_timeout(service(1.0, "late", log, "slow"), 0.1)
    assert r is None, f"expected None, got {r!r}"
    assert t.elapsed < 0.2, f"took {t.elapsed:.3f}s; the timeout was 0.1s"
    assert log == ["slow cancelled"], f"slow call wasn't cancelled: {log}"


@c.case("2a. fetch_with_retry: succeeds on the 3rd attempt")
async def _():
    calls = 0

    async def flaky():
        nonlocal calls
        calls += 1
        await asyncio.sleep(1.0 if calls < 3 else 0.01)
        return f"ok after {calls}"

    with Timer() as t:
        r = await mod.fetch_with_retry(flaky, attempts=5, per_try_timeout=0.05)
    assert r == "ok after 3", f"got {r!r}"
    assert calls == 3, f"expected 3 calls, got {calls}"
    assert t.elapsed < 0.3, f"took {t.elapsed:.3f}s; each try should be capped at 0.05s"


@c.case("2b. fetch_with_retry: all attempts time out -> TimeoutError")
async def _():
    calls = 0

    async def slow():
        nonlocal calls
        calls += 1
        await asyncio.sleep(1.0)

    with Timer() as t:
        try:
            await mod.fetch_with_retry(slow, attempts=3, per_try_timeout=0.05)
        except TimeoutError:
            pass
        else:
            raise AssertionError("expected TimeoutError")
    assert calls == 3, f"expected exactly 3 attempts, got {calls}"
    assert t.elapsed < 0.4, f"took {t.elapsed:.3f}s"


@c.case("2c. fetch_with_retry: non-timeout errors are not retried")
async def _():
    calls = 0

    async def broken():
        nonlocal calls
        calls += 1
        raise ConnectionError("refused")

    try:
        await mod.fetch_with_retry(broken, attempts=3, per_try_timeout=0.05)
    except ConnectionError:
        pass
    else:
        raise AssertionError("expected ConnectionError to propagate")
    assert calls == 1, f"ConnectionError was retried ({calls} calls)"


@c.case("3. first_responder: fastest wins, losers cancelled and finished")
async def _():
    log = []
    fetchers = [
        service(0.5, "replica-a", log, "a"),
        service(0.05, "replica-b", log, "b"),
        service(0.8, "replica-c", log, "c"),
    ]
    with Timer() as t:
        r = await mod.first_responder(fetchers)
    assert r == "replica-b", f"got {r!r}"
    assert t.elapsed < 0.2, f"took {t.elapsed:.3f}s; should return as soon as the fastest finishes"
    assert sorted(log) == ["a cancelled", "c cancelled"], (
        f"cancel log = {log}; cancel the losers AND await them so their cleanup runs before you return"
    )


@c.case("4. fetch_many_with_deadline: partial results, slow ones cancelled")
async def _():
    log = []
    delays = {1: 0.02, 2: 0.5, 3: 0.05, 4: 0.9}

    async def fetch(uid):
        return await service(delays[uid], {"id": uid}, log, f"user {uid}")()

    with Timer() as t:
        r = await mod.fetch_many_with_deadline([1, 2, 3, 4], fetch, 0.15)
    assert r == {1: {"id": 1}, 3: {"id": 3}}, f"got {r!r}"
    assert t.elapsed < 0.3, f"took {t.elapsed:.3f}s; deadline was 0.15s"
    assert sorted(log) == ["user 2 cancelled", "user 4 cancelled"], f"cancel log = {log}"


c.run()
