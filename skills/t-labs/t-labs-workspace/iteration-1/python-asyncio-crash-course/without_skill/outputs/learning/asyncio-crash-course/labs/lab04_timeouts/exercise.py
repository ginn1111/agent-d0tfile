"""Lab 4: timeouts. Replace each `raise NotImplementedError`."""

import asyncio
from typing import Any, Awaitable, Callable

Factory = Callable[[], Awaitable[Any]]          # zero-arg coroutine function
Fetch = Callable[[int], Awaitable[dict]]        # takes a user id


# 1. Result of fetch(), or None if it takes longer than `seconds`.
async def fetch_with_timeout(fetch: Factory, seconds: float) -> Any | None:
    raise NotImplementedError


# 2. Up to `attempts` tries, each limited to per_try_timeout. Raise TimeoutError if all time out.
async def fetch_with_retry(fetch: Factory, attempts: int, per_try_timeout: float) -> Any:
    raise NotImplementedError


# 3. Run all fetchers, return the fastest result, cancel (and wait for) the rest.
async def first_responder(fetchers: list[Factory]) -> Any:
    raise NotImplementedError


# 4. {user_id: user} for fetches finished before `deadline`; cancel the rest.
async def fetch_many_with_deadline(ids: list[int], fetch: Fetch, deadline: float) -> dict[int, dict]:
    raise NotImplementedError
