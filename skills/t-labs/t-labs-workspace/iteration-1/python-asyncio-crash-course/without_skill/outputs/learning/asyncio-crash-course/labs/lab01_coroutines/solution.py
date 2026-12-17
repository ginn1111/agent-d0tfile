"""Lab 1 reference solution."""

import asyncio

DELAY = 0.1


async def fetch_user(user_id: int) -> dict:
    # asyncio.sleep parks *this* coroutine and hands control back to the loop.
    # time.sleep here would hold the thread and freeze everything else.
    await asyncio.sleep(DELAY)
    return {"id": user_id, "name": f"user-{user_id}"}


async def fetch_users_sequential(ids: list[int]) -> list[dict]:
    # Each `await` waits for the previous call to finish -> total ~ len(ids) * DELAY.
    # `async` does not mean "parallel"; you need tasks/gather for that (labs 2-3).
    users = []
    for i in ids:
        users.append(await fetch_user(i))
    return users


def load_users(ids: list[int]) -> list[dict]:
    # asyncio.run creates a loop, runs the coroutine to completion, closes the loop.
    # Use it once, at the top of a program. Never inside a FastAPI handler:
    # uvicorn already runs a loop there, and asyncio.run would raise RuntimeError.
    return asyncio.run(fetch_users_sequential(ids))


async def get_display_name(user_id: int) -> str:
    # The bug: `fetch_user(user_id)` without await is a coroutine object, not a dict,
    # so ["name"] raised "TypeError: 'coroutine' object is not subscriptable"
    # (plus a "was never awaited" warning).
    user = await fetch_user(user_id)
    return user["name"].title()
