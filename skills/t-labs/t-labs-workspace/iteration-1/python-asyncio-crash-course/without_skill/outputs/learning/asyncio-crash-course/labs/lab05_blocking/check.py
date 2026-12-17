"""Self-check for lab 5. Usage: python3 labs/lab05_blocking/check.py [--solution] [-v]"""

import asyncio
import sys
from contextlib import asynccontextmanager
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _harness import Checker, Timer, load_target  # noqa: E402

mod = load_target(__file__)
c = Checker()
D = mod.DELAY


@asynccontextmanager
async def ticker(interval):
    """Counts how often a concurrent task gets to run. interval=0 -> every loop pass."""
    state = {"ticks": 0}

    async def tick():
        while True:
            await asyncio.sleep(interval)
            state["ticks"] += 1

    t = asyncio.create_task(tick())
    await asyncio.sleep(0)   # let it start
    try:
        yield state
    finally:
        t.cancel()


@c.case("1. call_legacy_concurrently: overlapping, ordered, loop stays responsive")
async def _():
    async with ticker(D / 10) as tk:
        with Timer() as t:
            out = await mod.call_legacy_concurrently([1, 2, 3, 4, 5])
    assert out == [2, 4, 6, 8, 10], f"got {out}"
    assert t.elapsed < D * 2.5, f"took {t.elapsed:.3f}s for 5 calls; expected ~{D}s (overlapping)"
    assert tk["ticks"] >= 3, f"ticker ran only {tk['ticks']} times; the loop was blocked"


@c.case("2. handle_order: same result, loop never frozen")
async def _():
    async with ticker(D / 10) as tk:
        out = await mod.handle_order(21)
    assert out == {"order_id": 21, "price": 42}, f"got {out}"
    assert tk["ticks"] >= 15, (
        f"ticker ran only {tk['ticks']} times in ~{2 * D}s (expected ~20): "
        "something in handle_order still blocks the loop"
    )


@c.case("3. sum_squares_cooperative: correct, and yields regularly")
async def _():
    n, chunk = 200_000, 1_000
    async with ticker(0) as tk:
        out = await mod.sum_squares_cooperative(n, chunk)
    assert out == sum(i * i for i in range(n)), "wrong sum"
    assert tk["ticks"] >= n // chunk // 2, (
        f"ticker ran {tk['ticks']} times; expected ~{n // chunk} (one per chunk). "
        "Are you awaiting asyncio.sleep(0) every `chunk` iterations?"
    )


c.run()
