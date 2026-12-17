"""Plausible wrong answer for Lab 04: catches CancelledError instead of
TimeoutError (asyncio.timeout converts the cancellation into TimeoutError at
the `async with` boundary), and swallows cancellation in guarded()."""
import asyncio


async def fetch_with_timeout(fetch, key, seconds, default):
    try:
        async with asyncio.timeout(seconds):
            return await fetch(key)
    except asyncio.CancelledError:  # wrong exception: TimeoutError escapes
        return default


async def fetch_all_within(fetch, keys, seconds):
    try:
        async with asyncio.timeout(seconds):
            return await asyncio.gather(*(fetch(k) for k in keys))
    except asyncio.CancelledError:
        return None


async def guarded(work, release):
    try:
        result = await work()
    except asyncio.CancelledError:
        release()
        return None  # swallows the cancellation: caller thinks the task finished normally
    release()
    return result
