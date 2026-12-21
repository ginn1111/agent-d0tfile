"""Lab 1: coroutines. Replace each `raise NotImplementedError` with your code."""

import asyncio

DELAY = 0.1  # seconds; pretend every "network call" takes this long


# 1. A coroutine that "fetches" a user.
async def fetch_user(user_id: int) -> dict:
    # Await asyncio.sleep(DELAY), then return {"id": user_id, "name": f"user-{user_id}"}
    raise NotImplementedError


# 2. Fetch several users one after another (sequential on purpose).
async def fetch_users_sequential(ids: list[int]) -> list[dict]:
    raise NotImplementedError


# 3. A *sync* entry point (think: a CLI script) that needs the users.
def load_users(ids: list[int]) -> list[dict]:
    # Hint: you can't `await` in a plain def. What starts an event loop?
    raise NotImplementedError


# 4. BUG HUNT: this has a bug. Run the checker, read the error, fix it.
async def get_display_name(user_id: int) -> str:
    user = fetch_user(user_id)
    return user["name"].title()
