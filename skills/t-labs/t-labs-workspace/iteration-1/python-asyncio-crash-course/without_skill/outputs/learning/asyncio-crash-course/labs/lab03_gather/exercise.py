"""Lab 3: gather & TaskGroup. Replace each `raise NotImplementedError`."""

import asyncio
from typing import Awaitable, Callable

DELAY = 0.1
Fetch = Callable[[int], Awaitable[dict]]


# ---- provided, don't edit -------------------------------------------------
class UserNotFound(Exception):
    pass


async def fetch_user(user_id: int) -> dict:
    await asyncio.sleep(DELAY)
    return {"id": user_id, "name": f"user-{user_id}"}


async def fetch_user_flaky(user_id: int) -> dict:
    await asyncio.sleep(DELAY)
    if user_id < 0:
        raise UserNotFound(user_id)
    return {"id": user_id, "name": f"user-{user_id}"}
# ---------------------------------------------------------------------------


# 1. Concurrent fetch with asyncio.gather.
async def fetch_all(ids: list[int]) -> list[dict]:
    raise NotImplementedError


# 2. Partial results: {"users": [...], "failed": [ids...]}. Use fetch_user_flaky.
async def fetch_all_tolerant(ids: list[int]) -> dict:
    raise NotImplementedError


# 3. At most `limit` calls to `fetch` in flight at any moment.
async def fetch_bounded(ids: list[int], limit: int, fetch: Fetch) -> list[dict]:
    raise NotImplementedError


# 4. All-or-nothing with asyncio.TaskGroup.
async def fetch_all_or_nothing(ids: list[int], fetch: Fetch) -> list[dict]:
    raise NotImplementedError
