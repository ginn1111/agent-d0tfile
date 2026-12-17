# Lab 3: gather, partial failure, bounded concurrency, TaskGroup

Concepts: [concepts.md §4](../../concepts.md#4-gather-and-taskgroup-fan-out--fan-in).
Time: ~40 min.

```bash
python3 labs/lab03_gather/check.py
```

Provided at the top of `exercise.py`: `fetch_user`, plus `UserNotFound`, raised by
`fetch_user_flaky` for any negative id.

## Exercises

1. **`fetch_all(ids)`**: fetch every user concurrently with `asyncio.gather`; results in `ids` order.
   (Compare with your lab 2 version: same behaviour, one line.)
2. **`fetch_all_tolerant(ids)`**: use `fetch_user_flaky`. Some ids fail. Don't let one
   failure lose the rest: return `{"users": [...successful users, in ids order...],
   "failed": [...ids that raised UserNotFound, in ids order...]}`.
   Any *other* exception type should propagate (raise it), not be counted as "failed".
3. **`fetch_bounded(ids, limit, fetch)`**: fetch all ids concurrently, but with **at most
   `limit` calls in flight** at once. `fetch` is the coroutine function to call
   (the checker passes an instrumented one that measures concurrency). Results in `ids` order.
4. **`fetch_all_or_nothing(ids, fetch)`**: all-or-nothing semantics with `asyncio.TaskGroup`.
   If every fetch succeeds, return the users in order. If any raises, the others must be
   **cancelled right away** and the error must propagate as an `ExceptionGroup` (just let
   TaskGroup do its job, don't catch it). The checker times this: waiting for the slow
   calls to finish counts as a failure.

## Observe (not checked, 2 minutes, worth it)

Paste this into a scratch file and run it. It shows why exercise 4 uses TaskGroup:

```python
import asyncio

async def slow(i):
    await asyncio.sleep(0.5)
    print("slow", i, "finished (nobody is waiting for me)")

async def boom():
    await asyncio.sleep(0.1)
    raise ValueError("boom")

async def main():
    try:
        await asyncio.gather(slow(1), slow(2), boom())
    except ValueError as e:
        print("gather raised:", e)
    await asyncio.sleep(1)   # keep the loop alive and watch the orphans finish

asyncio.run(main())
```

Then replace the `gather` with a `TaskGroup` and `except* ValueError`. What changes?
