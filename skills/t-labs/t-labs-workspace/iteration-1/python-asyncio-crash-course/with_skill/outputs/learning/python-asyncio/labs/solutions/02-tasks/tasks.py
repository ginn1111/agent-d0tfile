"""Lab 02 reference solution."""
import asyncio


async def fetch_two(fetch, a, b):
    task_a = asyncio.create_task(fetch(a))  # both scheduled before we wait on either
    task_b = asyncio.create_task(fetch(b))
    return await task_a, await task_b


async def start_background(coro, registry):
    task = asyncio.create_task(coro)
    registry.add(task)                         # strong reference: the loop only keeps a weak one
    task.add_done_callback(registry.discard)   # drop it once finished
    return task
