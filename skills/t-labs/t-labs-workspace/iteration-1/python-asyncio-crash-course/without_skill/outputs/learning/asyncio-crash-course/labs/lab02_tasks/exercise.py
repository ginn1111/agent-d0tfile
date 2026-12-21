"""Lab 2: tasks and cancellation. Replace each `raise NotImplementedError`."""

import asyncio

DELAY = 0.1
CHUNK_DELAY = 0.05


# ---- provided, don't edit -------------------------------------------------
async def fetch_user(user_id: int) -> dict:
    await asyncio.sleep(DELAY)
    return {"id": user_id, "name": f"user-{user_id}"}


async def heartbeat(beats: list, interval: float) -> None:
    """Runs forever, appending a timestamp every `interval` seconds."""
    loop = asyncio.get_running_loop()
    while True:
        await asyncio.sleep(interval)
        beats.append(loop.time())
# ---------------------------------------------------------------------------


# 1. All fetches overlap: total time ~DELAY. Use asyncio.create_task.
async def fetch_users_concurrent(ids: list[int]) -> list[dict]:
    raise NotImplementedError


# 2. Run heartbeat in the background during the work, then cancel it cleanly.
async def run_with_heartbeat(work_seconds: float, interval: float) -> int:
    beats: list = []
    raise NotImplementedError


# 3. Download chunks; always log "cleanup" last, even when cancelled.
async def download(n_chunks: int, log: list) -> None:
    raise NotImplementedError


# 4. Fire-and-forget helper that keeps strong references to its tasks.
class BackgroundJobs:
    def __init__(self):
        self._tasks: set[asyncio.Task] = set()

    def spawn(self, coro) -> asyncio.Task:
        raise NotImplementedError

    def pending(self) -> int:
        raise NotImplementedError

    async def wait_all(self) -> None:
        raise NotImplementedError
