"""Lab 3 reference solution."""

import asyncio
from typing import Awaitable, Callable

DELAY = 0.1
Fetch = Callable[[int], Awaitable[dict]]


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


async def fetch_all(ids: list[int]) -> list[dict]:
    # gather wraps each coroutine in a task and returns results in argument order.
    return await asyncio.gather(*(fetch_user(i) for i in ids))


async def fetch_all_tolerant(ids: list[int]) -> dict:
    # return_exceptions=True: exceptions come back as values instead of being raised,
    # so one failure doesn't throw away the other results.
    results = await asyncio.gather(*(fetch_user_flaky(i) for i in ids), return_exceptions=True)
    users, failed = [], []
    for user_id, r in zip(ids, results):
        if isinstance(r, UserNotFound):
            failed.append(user_id)
        elif isinstance(r, BaseException):
            raise r   # unexpected error: don't hide it
        else:
            users.append(r)
    return {"users": users, "failed": failed}


async def fetch_bounded(ids: list[int], limit: int, fetch: Fetch) -> list[dict]:
    # Semaphore(limit): at most `limit` coroutines inside `async with sem` at once.
    # All tasks are created immediately; the extras wait on the semaphore.
    sem = asyncio.Semaphore(limit)

    async def one(i: int) -> dict:
        async with sem:
            return await fetch(i)

    return await asyncio.gather(*(one(i) for i in ids))


async def fetch_all_or_nothing(ids: list[int], fetch: Fetch) -> list[dict]:
    # TaskGroup: when one task fails, the others are cancelled, and the block
    # raises ExceptionGroup once everything has stopped. No orphaned tasks.
    async with asyncio.TaskGroup() as tg:
        tasks = [tg.create_task(fetch(i)) for i in ids]
    return [t.result() for t in tasks]
