"""Lab 2 reference solution."""

import asyncio

DELAY = 0.1
CHUNK_DELAY = 0.05


async def fetch_user(user_id: int) -> dict:
    await asyncio.sleep(DELAY)
    return {"id": user_id, "name": f"user-{user_id}"}


async def heartbeat(beats: list, interval: float) -> None:
    loop = asyncio.get_running_loop()
    while True:
        await asyncio.sleep(interval)
        beats.append(loop.time())


async def fetch_users_concurrent(ids: list[int]) -> list[dict]:
    # Create ALL tasks first: each starts running as soon as we hit an await.
    # Then await them in order; the later ones are usually already done.
    # (Awaiting each task right after creating it would be sequential again.)
    tasks = [asyncio.create_task(fetch_user(i)) for i in ids]
    return [await t for t in tasks]


async def run_with_heartbeat(work_seconds: float, interval: float) -> int:
    beats: list = []
    hb = asyncio.create_task(heartbeat(beats, interval))
    try:
        await asyncio.sleep(work_seconds)       # the "work"
    finally:
        hb.cancel()                             # request cancellation...
        try:
            await hb                            # ...and wait until it has really stopped
        except asyncio.CancelledError:
            pass                                # expected: we cancelled it ourselves
    return len(beats)


async def download(n_chunks: int, log: list) -> None:
    # try/finally runs cleanup on success, on errors, AND on cancellation,
    # without swallowing the CancelledError. The task still ends up cancelled.
    try:
        for i in range(n_chunks):
            await asyncio.sleep(CHUNK_DELAY)
            log.append(f"chunk {i}")
        log.append("done")
    finally:
        log.append("cleanup")


class BackgroundJobs:
    def __init__(self):
        self._tasks: set[asyncio.Task] = set()

    def spawn(self, coro) -> asyncio.Task:
        task = asyncio.create_task(coro)
        # The event loop only keeps a WEAK reference to tasks; without this set
        # a fire-and-forget task can be garbage-collected mid-flight.
        self._tasks.add(task)
        task.add_done_callback(self._tasks.discard)
        return task

    def pending(self) -> int:
        return len(self._tasks)

    async def wait_all(self) -> None:
        # Copy: the done-callbacks mutate the set while we wait.
        await asyncio.gather(*list(self._tasks), return_exceptions=True)
