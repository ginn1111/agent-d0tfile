"""Lab 04 reference solution (Python 3.11+ for asyncio.timeout)."""
import asyncio


async def fetch_with_timeout(fetch, key, seconds, default):
    try:
        async with asyncio.timeout(seconds):
            return await fetch(key)
    except TimeoutError:  # caught OUTSIDE the `async with` block
        return default


async def fetch_all_within(fetch, keys, seconds):
    try:
        async with asyncio.timeout(seconds):
            return await asyncio.gather(*(fetch(k) for k in keys))
    except TimeoutError:  # gather was cancelled, which cancels every unfinished fetch
        return None


async def guarded(work, release):
    try:
        return await work()
    finally:  # runs on success, on error, and on CancelledError, which then keeps propagating
        release()
