"""Self-check for lab 1. Usage: python3 labs/lab01_coroutines/check.py [--solution] [-v]"""

import asyncio
import inspect
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _harness import Checker, Timer, load_target  # noqa: E402

mod = load_target(__file__)
c = Checker()
D = mod.DELAY


@c.case("1. fetch_user is a coroutine function returning the right dict")
async def _():
    assert inspect.iscoroutinefunction(mod.fetch_user), "fetch_user must be defined with `async def`"
    with Timer() as t:
        user = await mod.fetch_user(7)
    assert user == {"id": 7, "name": "user-7"}, f"got {user!r}"
    assert t.elapsed >= D * 0.9, f"took {t.elapsed:.3f}s; did you await asyncio.sleep(DELAY)?"


@c.case("1b. fetch_user yields to the event loop while waiting (no time.sleep)")
async def _():
    ticks = 0

    async def ticker():
        nonlocal ticks
        while True:
            await asyncio.sleep(D / 10)
            ticks += 1

    t = asyncio.create_task(ticker())
    await mod.fetch_user(1)
    t.cancel()
    assert ticks >= 3, (
        f"a concurrent ticker only ran {ticks} times during fetch_user; "
        "something is blocking the loop (time.sleep?)"
    )


@c.case("2. fetch_users_sequential returns users in order, one call at a time")
async def _():
    ids = [3, 1, 2]
    with Timer() as t:
        users = await mod.fetch_users_sequential(ids)
    assert [u["id"] for u in users] == ids, f"got ids {[u['id'] for u in users]}"
    assert t.elapsed >= len(ids) * D * 0.9, (
        f"took {t.elapsed:.3f}s, expected ~{len(ids) * D:.1f}s: this one should be sequential"
    )


@c.case("3. load_users is a plain def that runs the async code")
def _():
    assert not inspect.iscoroutinefunction(mod.load_users), "load_users must be a plain `def`"
    users = mod.load_users([1, 2])
    assert not inspect.iscoroutine(users), "you returned a coroutine object; something has to run it"
    assert [u["id"] for u in users] == [1, 2], f"got {users!r}"


@c.case("4. get_display_name awaits properly")
async def _():
    name = await mod.get_display_name(5)
    assert name == "User-5", f"got {name!r}"


c.run()
