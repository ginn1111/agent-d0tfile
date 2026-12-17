"""Self-check for lab 2. Usage: python3 labs/lab02_tasks/check.py [--solution] [-v]"""

import asyncio
import gc
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from _harness import Checker, Timer, load_target  # noqa: E402

mod = load_target(__file__)
c = Checker()
D = mod.DELAY


def leftover_tasks():
    me = asyncio.current_task()
    return [t for t in asyncio.all_tasks() if t is not me and not t.done()]


@c.case("1. fetch_users_concurrent: right order, ~DELAY total")
async def _():
    ids = [5, 3, 9, 1, 7]
    with Timer() as t:
        users = await mod.fetch_users_concurrent(ids)
    assert [u["id"] for u in users] == ids, f"order wrong: {[u['id'] for u in users]}"
    assert t.elapsed < D * 2, (
        f"took {t.elapsed:.3f}s for {len(ids)} calls; expected ~{D}s. "
        "Are you awaiting each task right after creating it?"
    )


@c.case("2. run_with_heartbeat: counts beats and leaves no task running")
async def _():
    n = await mod.run_with_heartbeat(0.32, 0.05)
    assert 5 <= n <= 7, f"expected ~6 beats for 0.32s at 0.05s interval, got {n}"
    left = leftover_tasks()
    assert not left, f"{len(left)} task(s) still running after return: did you cancel AND await the heartbeat?"


@c.case("3a. download: finishes normally with cleanup last")
async def _():
    log = []
    await mod.download(3, log)
    assert log == ["chunk 0", "chunk 1", "chunk 2", "done", "cleanup"], f"got {log}"


@c.case("3b. download: cancelled mid-way still cleans up and stays cancelled")
async def _():
    log = []
    task = asyncio.create_task(mod.download(10, log))
    await asyncio.sleep(mod.CHUNK_DELAY * 2.5)
    task.cancel()
    try:
        await task
    except asyncio.CancelledError:
        pass
    assert task.cancelled(), "task did not end as cancelled: you swallowed CancelledError"
    assert log[-1] == "cleanup", f"last log entry should be 'cleanup', got {log}"
    assert "done" not in log, f"'done' logged although cancelled: {log}"
    assert log[:2] == ["chunk 0", "chunk 1"], f"expected 2 chunks before cancel, got {log}"


@c.case("4. BackgroundJobs keeps references, tracks pending, waits")
async def _():
    jobs = mod.BackgroundJobs()
    results = []

    async def work(i):
        await asyncio.sleep(0.05)
        results.append(i)

    for i in range(5):
        jobs.spawn(work(i))   # note: return value deliberately dropped
    gc.collect()
    assert jobs.pending() == 5, f"pending() should be 5 right after spawning, got {jobs.pending()}"
    await jobs.wait_all()
    assert sorted(results) == [0, 1, 2, 3, 4], f"not all jobs ran: {results}"
    await asyncio.sleep(0)   # let done-callbacks run
    assert jobs.pending() == 0, f"finished tasks should be dropped, pending()={jobs.pending()}"


c.run()
