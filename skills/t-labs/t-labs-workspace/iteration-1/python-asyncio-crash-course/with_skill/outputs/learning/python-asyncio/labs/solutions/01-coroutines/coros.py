"""Lab 01 reference solution."""
import asyncio


async def greet(name):
    await asyncio.sleep(0.05)
    return f"hello, {name}"


async def load_profile(fetch, user_id):
    user = await fetch(f"user:{user_id}")
    orders = await fetch(f"orders:{user_id}")
    return {"user": user, "orders": orders}


def profile_view(fetch, user_id):
    return asyncio.run(load_profile(fetch, user_id))


if __name__ == "__main__":
    async def demo_fetch(key):
        await asyncio.sleep(0.1)
        return f"data:{key}"

    print(asyncio.run(greet("ada")))
    print(profile_view(demo_fetch, 7))
