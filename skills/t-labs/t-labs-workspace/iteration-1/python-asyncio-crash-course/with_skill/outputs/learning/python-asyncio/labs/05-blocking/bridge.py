"""Lab 05: blocking code. Fill in the two functions below.

Run the demo:   python3 bridge.py
Run the check:  python3 check.py
"""
import asyncio


async def run_blocking(fn, *args):
    """Call the *sync*, blocking function fn(*args) without freezing the event loop.

    Return its result.
    """
    raise NotImplementedError


async def handle_request(user_id, db, fetch):
    """An endpoint body that mixes a legacy sync DB driver with an async HTTP client.

    db.get(f"user:{user_id}")       -> blocking call (like a Flask-era driver)
    await fetch(f"orders:{user_id}") -> async call
    Run both at the same time; don't block the loop.
    Return {"user": <db result>, "orders": <fetch result>}.
    """
    raise NotImplementedError


if __name__ == "__main__":
    import time

    def legacy_lookup(key):
        time.sleep(0.2)  # a sync driver doing network I/O
        return f"row:{key}"

    class DemoDB:
        get = staticmethod(legacy_lookup)

    async def demo_fetch(key):
        await asyncio.sleep(0.2)
        return f"data:{key}"

    async def main():
        start = time.perf_counter()
        print(await run_blocking(legacy_lookup, "x"), f"{time.perf_counter() - start:.2f}s")
        start = time.perf_counter()
        print(await handle_request(7, DemoDB(), demo_fetch), f"{time.perf_counter() - start:.2f}s")

    asyncio.run(main())
