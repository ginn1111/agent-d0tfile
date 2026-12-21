"""Lab 4 reference solution."""

import asyncio
from typing import Any, Awaitable, Callable

Factory = Callable[[], Awaitable[Any]]
Fetch = Callable[[int], Awaitable[dict]]


async def fetch_with_timeout(fetch: Factory, seconds: float) -> Any | None:
    # When the deadline passes, the await inside the block is cancelled;
    # leaving the block turns that cancellation into TimeoutError.
    try:
        async with asyncio.timeout(seconds):
            return await fetch()
    except TimeoutError:
        return None
    # Equivalent, works on Python < 3.11 too:
    #   try:
    #       return await asyncio.wait_for(fetch(), timeout=seconds)
    #   except asyncio.TimeoutError:
    #       return None


async def fetch_with_retry(fetch: Factory, attempts: int, per_try_timeout: float) -> Any:
    for attempt in range(attempts):
        try:
            async with asyncio.timeout(per_try_timeout):
                return await fetch()      # fresh coroutine every attempt
        except TimeoutError:
            if attempt == attempts - 1:
                raise                     # out of attempts: surface the timeout
            # (production: add backoff here, e.g. await asyncio.sleep(0.1 * 2**attempt))
    raise ValueError("attempts must be >= 1")


async def first_responder(fetchers: list[Factory]) -> Any:
    tasks = [asyncio.create_task(f()) for f in fetchers]
    try:
        done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
    finally:
        # Cancel everything still running, even if WE were cancelled while waiting.
        for t in tasks:
            if not t.done():
                t.cancel()
        # cancel() only *requests* cancellation; gather waits until they've stopped.
        await asyncio.gather(*tasks, return_exceptions=True)
    return done.pop().result()   # re-raises if the winner failed


async def fetch_many_with_deadline(ids: list[int], fetch: Fetch, deadline: float) -> dict[int, dict]:
    tasks = {asyncio.create_task(fetch(i)): i for i in ids}
    # asyncio.wait with timeout= does NOT raise and does NOT cancel; it just reports.
    done, pending = await asyncio.wait(tasks, timeout=deadline)
    for t in pending:
        t.cancel()
    await asyncio.gather(*pending, return_exceptions=True)
    return {tasks[t]: t.result() for t in done if not t.cancelled() and t.exception() is None}
