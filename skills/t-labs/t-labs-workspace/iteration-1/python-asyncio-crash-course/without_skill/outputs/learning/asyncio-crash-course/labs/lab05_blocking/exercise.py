"""Lab 5: don't block the loop. Replace each `raise NotImplementedError`, fix the bug hunt."""

import asyncio
import time

DELAY = 0.1


# ---- provided, don't edit -------------------------------------------------
def legacy_sync_call(x: int) -> int:
    """A sync library call (think requests.get). Blocks the calling thread."""
    time.sleep(DELAY)
    return x * 2
# ---------------------------------------------------------------------------


# 1. Run legacy_sync_call for all xs, overlapping, without blocking the loop.
async def call_legacy_concurrently(xs: list[int]) -> list[int]:
    raise NotImplementedError


# 2. BUG HUNT: ported from Flask. Correct result, but it freezes the event loop.
async def handle_order(order_id: int) -> dict:
    time.sleep(DELAY)                       # "wait for the rate limiter"
    price = legacy_sync_call(order_id)      # "call the pricing service"
    return {"order_id": order_id, "price": price}


# 3. CPU-bound loop that yields to the event loop every `chunk` iterations.
async def sum_squares_cooperative(n: int, chunk: int) -> int:
    raise NotImplementedError
