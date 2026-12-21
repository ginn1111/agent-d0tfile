"""Lab 01: coroutines. Fill in the three functions below.

Run the demo:   python3 coros.py
Run the check:  python3 check.py
"""
import asyncio


async def greet(name):
    """Wait 0.05 s without blocking (asyncio.sleep), then return "hello, <name>"."""
    raise NotImplementedError


async def load_profile(fetch, user_id):
    """Await fetch(f"user:{user_id}"), then await fetch(f"orders:{user_id}").

    `fetch` is an async function (think: an async HTTP client call).
    Return {"user": <first result>, "orders": <second result>}.
    """
    raise NotImplementedError


def profile_view(fetch, user_id):
    """A plain sync function, like a Flask view.

    Run load_profile(fetch, user_id) to completion and return its dict.
    """
    raise NotImplementedError


if __name__ == "__main__":
    async def demo_fetch(key):
        await asyncio.sleep(0.1)
        return f"data:{key}"

    print(asyncio.run(greet("ada")))
    print(profile_view(demo_fetch, 7))
