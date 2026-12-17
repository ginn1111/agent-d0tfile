"""Lab 5 reference solution."""

import asyncio
import time

DELAY = 0.1


def legacy_sync_call(x: int) -> int:
    time.sleep(DELAY)
    return x * 2


async def call_legacy_concurrently(xs: list[int]) -> list[int]:
    # to_thread runs the sync function in the default thread pool and gives us an
    # awaitable. The loop thread stays free; the blocking happens in worker threads.
    return await asyncio.gather(*(asyncio.to_thread(legacy_sync_call, x) for x in xs))


async def handle_order(order_id: int) -> dict:
    # Problem 1: time.sleep -> asyncio.sleep (the async-native wait).
    await asyncio.sleep(DELAY)
    # Problem 2: a sync library call -> push it to a thread.
    # (Better long-term: switch to an async client, e.g. httpx.AsyncClient.)
    price = await asyncio.to_thread(legacy_sync_call, order_id)
    return {"order_id": order_id, "price": price}
    # Alternative in FastAPI: declare the endpoint with plain `def` and keep the
    # sync code as-is; FastAPI then runs it in its threadpool, like Flask would.


async def sum_squares_cooperative(n: int, chunk: int) -> int:
    total = 0
    for i in range(n):
        total += i * i
        if i % chunk == chunk - 1:
            await asyncio.sleep(0)   # "let others run, then come straight back"
    return total
