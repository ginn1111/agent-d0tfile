"""Lab 02: tasks. Fill in the two functions below.

Run the demo:   python3 tasks.py
Run the check:  python3 check.py
"""
import asyncio


async def fetch_two(fetch, a, b):
    """Run fetch(a) and fetch(b) at the same time; return (result_a, result_b).

    If each fetch takes 0.2 s, the whole call should take ~0.2 s, not 0.4 s.
    """
    raise NotImplementedError


async def start_background(coro, registry):
    """Schedule `coro` as a background task and return the Task.

    Keep a strong reference to the task in the set `registry` while it runs,
    and make sure it removes itself from `registry` when it finishes.
    """
    raise NotImplementedError


if __name__ == "__main__":
    import time

    async def demo_fetch(key):
        await asyncio.sleep(0.2)
        return f"data:{key}"

    async def main():
        start = time.perf_counter()
        print(await fetch_two(demo_fetch, "a", "b"), f"{time.perf_counter() - start:.2f}s")
        running = set()
        task = await start_background(demo_fetch("bg"), running)
        print("while running:", running)
        print("result:", await task)
        await asyncio.sleep(0)
        print("after done:", running)

    asyncio.run(main())
