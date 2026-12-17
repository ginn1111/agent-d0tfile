# Lab 2: tasks and cancellation

Concepts: [concepts.md §3](../../concepts.md#3-tasks-actually-running-things-concurrently).
Time: ~30 min.

```bash
python3 labs/lab02_tasks/check.py
```

`fetch_user` is provided at the top of `exercise.py` (same as lab 1). Don't edit it.

## Exercises

1. **`fetch_users_concurrent(ids)`**: same result as lab 1's sequential version,
   but in ~`DELAY` total instead of `len(ids) * DELAY`. Use `asyncio.create_task`
   (no `gather` yet, that's lab 3). Results must stay in the order of `ids`.
2. **`run_with_heartbeat(work_seconds, interval)`**: start `heartbeat(beats, interval)`
   (provided) as a background task, do the "work" (`await asyncio.sleep(work_seconds)`),
   then stop the heartbeat **by cancelling it** and wait until it has actually finished.
   Return how many beats were recorded. The checker fails if you leave a task running.
3. **`download(n_chunks, log)`**: a coroutine that "downloads" `n_chunks` chunks
   (`await asyncio.sleep(CHUNK_DELAY)` then `log.append(f"chunk {i}")` for i = 0..n-1)
   and then appends `"done"`. Whether it finishes or is **cancelled**, it must append
   `"cleanup"` last. A cancelled download must still end up cancelled (don't swallow the cancellation).
4. **`BackgroundJobs`**: a tiny fire-and-forget helper. `spawn(coro)` starts a task and
   **keeps a strong reference** until the task finishes (then drops it). `pending()`
   returns how many are still running. `wait_all()` waits for everything spawned so far.
   This is the pattern the asyncio docs recommend for `create_task` without a variable.

## Think about (not checked)

- In exercise 1, what changes if you `await` each task right after creating it, inside the same loop?
- In exercise 3, why is `try/finally` better than `except asyncio.CancelledError: ...cleanup...`?
- What does the loop print if a spawned task raises and nobody ever awaits it?
