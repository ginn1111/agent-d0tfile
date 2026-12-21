"""Self-check for lab 3. Usage: python3 labs/lab03_gather/check.py [--solution] [-v]"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _harness import Checker, Timer, load_target  # noqa: E402

mod = load_target(__file__)
c = Checker()
D = mod.DELAY


@c.case("1. fetch_all: concurrent, ordered")
async def _():
    ids = [4, 2, 8, 6]
    with Timer() as t:
        users = await mod.fetch_all(ids)
    assert [u["id"] for u in users] == ids, f"order wrong: {users}"
    assert t.elapsed < D * 2, f"took {t.elapsed:.3f}s, expected ~{D}s"


@c.case("2a. fetch_all_tolerant: keeps successes, lists failures")
async def _():
    with Timer() as t:
        out = await mod.fetch_all_tolerant([1, -2, 3, -4, 5])
    assert isinstance(out, dict), f"expected a dict, got {type(out).__name__}"
    assert [u["id"] for u in out.get("users", [])] == [1, 3, 5], f"users wrong: {out}"
    assert out.get("failed") == [-2, -4], f"failed wrong: {out}"
    assert t.elapsed < D * 2, f"took {t.elapsed:.3f}s; should still be concurrent"


@c.case("2b. fetch_all_tolerant: unexpected exceptions still propagate")
async def _():
    original = mod.fetch_user_flaky

    async def broken(user_id):
        await asyncio.sleep(0.01)
        if user_id == 99:
            raise ConnectionError("database on fire")
        return await original(user_id)

    mod.fetch_user_flaky = broken
    try:
        try:
            await mod.fetch_all_tolerant([1, 99, -1])
        except ConnectionError:
            return
        raise AssertionError("a ConnectionError was swallowed; only UserNotFound counts as 'failed'")
    finally:
        mod.fetch_user_flaky = original


@c.case("3. fetch_bounded: never more than `limit` in flight, still concurrent")
async def _():
    in_flight = peak = 0

    async def tracked(user_id):
        nonlocal in_flight, peak
        in_flight += 1
        peak = max(peak, in_flight)
        try:
            await asyncio.sleep(0.05)
            return {"id": user_id}
        finally:
            in_flight -= 1

    ids = list(range(12))
    with Timer() as t:
        users = await mod.fetch_bounded(ids, 3, tracked)
    assert [u["id"] for u in users] == ids, "results out of order"
    assert peak <= 3, f"peak concurrency was {peak}, limit was 3"
    assert peak == 3, f"peak concurrency was only {peak}; you're under-using the limit"
    assert t.elapsed < 0.05 * 4 * 1.8, f"took {t.elapsed:.3f}s, expected ~0.2s (12 calls / 3 at a time)"


@c.case("4a. fetch_all_or_nothing: all succeed -> ordered list")
async def _():
    async def ok(user_id):
        await asyncio.sleep(0.05)
        return {"id": user_id}

    with Timer() as t:
        users = await mod.fetch_all_or_nothing([3, 1, 2], ok)
    assert [u["id"] for u in users] == [3, 1, 2], f"got {users}"
    assert t.elapsed < 0.1, f"took {t.elapsed:.3f}s; should be concurrent"


@c.case("4b. fetch_all_or_nothing: one failure cancels the rest, raises ExceptionGroup")
async def _():
    finished = []
    cancelled = []

    async def mixed(user_id):
        try:
            if user_id < 0:
                await asyncio.sleep(0.02)
                raise mod.UserNotFound(user_id)
            await asyncio.sleep(0.5)
            finished.append(user_id)
            return {"id": user_id}
        except asyncio.CancelledError:
            cancelled.append(user_id)
            raise

    got = None
    with Timer() as t:
        try:
            await mod.fetch_all_or_nothing([1, 2, -3, 4], mixed)
        except* mod.UserNotFound as eg:
            got = eg
    assert got is not None, "expected an ExceptionGroup containing UserNotFound"
    assert t.elapsed < 0.25, f"took {t.elapsed:.3f}s: you waited for the slow calls instead of cancelling them"
    assert not finished, f"these calls ran to completion but should have been cancelled: {finished}"
    assert sorted(cancelled) == [1, 2, 4], f"expected 1, 2, 4 to be cancelled, got {cancelled}"


c.run()
