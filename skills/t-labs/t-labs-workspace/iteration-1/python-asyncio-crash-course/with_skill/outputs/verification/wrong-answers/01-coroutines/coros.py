"""Plausible wrong answer for Lab 01: forgets `await` on the fetches (classic mistake)."""
import asyncio


async def greet(name):
    await asyncio.sleep(0.05)
    return f"hello, {name}"


async def load_profile(fetch, user_id):
    user = fetch(f"user:{user_id}")      # missing await
    orders = fetch(f"orders:{user_id}")  # missing await
    return {"user": user, "orders": orders}


def profile_view(fetch, user_id):
    return asyncio.run(load_profile(fetch, user_id))
