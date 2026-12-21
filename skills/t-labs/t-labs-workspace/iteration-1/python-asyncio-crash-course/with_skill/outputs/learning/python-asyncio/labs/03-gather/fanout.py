"""Lab 03: gather. Fill in the two functions below.

Run the demo:   python3 fanout.py
Run the check:  python3 check.py
"""
import asyncio


async def fetch_all(fetch, keys):
    """Fetch every key concurrently; return the results as a list in the SAME order as `keys`."""
    raise NotImplementedError


async def fetch_all_safe(fetch, keys):
    """Like fetch_all, but one failing fetch must not lose the others' results.

    Return {"ok": {key: result, ...}, "failed": {key: "<ExceptionClassName>", ...}}
    e.g. {"ok": {"a": "data:a"}, "failed": {"b": "ValueError"}}
    """
    raise NotImplementedError


if __name__ == "__main__":
    import time

    async def demo_fetch(key):
        await asyncio.sleep(0.1 * len(key))
        if key == "bad":
            raise ValueError("boom")
        return f"data:{key}"

    async def main():
        start = time.perf_counter()
        print(await fetch_all(demo_fetch, ["ccc", "bb", "a"]), f"{time.perf_counter() - start:.2f}s")
        print(await fetch_all_safe(demo_fetch, ["a", "bad", "bb"]))

    asyncio.run(main())
