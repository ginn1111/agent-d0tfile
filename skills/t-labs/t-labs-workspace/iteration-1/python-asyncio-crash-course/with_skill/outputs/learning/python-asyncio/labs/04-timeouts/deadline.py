"""Lab 04: timeouts and cancellation. Fill in the three functions below.

Run the demo:   python3 deadline.py
Run the check:  python3 check.py
"""
import asyncio


async def fetch_with_timeout(fetch, key, seconds, default):
    """Return await fetch(key), or `default` if it takes longer than `seconds`.

    Use asyncio.timeout(). The slow fetch must be cancelled, not left running.
    """
    raise NotImplementedError


async def fetch_all_within(fetch, keys, seconds):
    """Fetch all keys concurrently (results in input order) under ONE overall deadline.

    Return the list of results, or None if the whole batch didn't finish in `seconds`.
    """
    raise NotImplementedError


async def guarded(work, release):
    """Return await work(), and ALWAYS call release() exactly once afterwards.

    That includes when the task running guarded() is cancelled: release(),
    then let the cancellation carry on (don't swallow it).
    """
    raise NotImplementedError


if __name__ == "__main__":
    async def demo_fetch(key):
        await asyncio.sleep(0.05 if key == "fast" else 1.0)
        return f"data:{key}"

    async def main():
        print(await fetch_with_timeout(demo_fetch, "fast", 0.2, "fallback"))
        print(await fetch_with_timeout(demo_fetch, "slow", 0.2, "fallback"))
        print(await fetch_all_within(demo_fetch, ["fast", "fast"], 0.2))
        print(await fetch_all_within(demo_fetch, ["fast", "slow"], 0.2))

    asyncio.run(main())
