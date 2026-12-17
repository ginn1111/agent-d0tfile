# Lab 02: Tasks

**Objective.** After this lab you can run two coroutines concurrently with `asyncio.create_task()`, and start a background task that won't be garbage-collected mid-flight.

**Purpose.** In Lab 01, two awaits in a row took the *sum* of their times. A FastAPI endpoint that calls the user service and the orders service should take the time of the *slower* one. Tasks are how you get that. Background tasks (send an email, warm a cache) are the other everyday use, and they come with one trap the docs warn about explicitly. Source: [asyncio docs: Creating tasks](https://docs.python.org/3/library/asyncio-task.html#creating-tasks), [Task object](https://docs.python.org/3/library/asyncio-task.html#task-object).

## Concepts (read first)

- `task = asyncio.create_task(coro)` wraps a coroutine in a **Task** and **schedules** it on the running event loop. It starts running at the next point where your current coroutine yields (any `await` that actually waits). You don't have to await it for it to run.
- `await task` waits for it to finish and gives you its return value (or re-raises its exception). A Task is an awaitable, like a coroutine.
- Concurrency comes from **creating all the tasks first, then awaiting**:
  ```python
  t1 = asyncio.create_task(slow("a"))   # scheduled
  t2 = asyncio.create_task(slow("b"))   # scheduled
  a = await t1                          # both run while we wait here
  b = await t2                          # likely already done
  ```
  `await asyncio.create_task(x)` on one line gives you nothing over `await x`: you wait before the next one is even created.
- This is still **one thread**. Tasks take turns at `await` points. That's why it works for I/O (waiting on the network) and doesn't make CPU-heavy code faster.
- **Keep a reference to background tasks.** The docs: "The event loop only keeps weak references to tasks. A task that isn't referenced elsewhere may get garbage collected at any time, even before it's done." The recommended pattern:
  ```python
  background_tasks = set()
  task = asyncio.create_task(some_coro())
  background_tasks.add(task)
  task.add_done_callback(background_tasks.discard)
  ```
- `create_task` needs a running loop. Call it from inside a coroutine, not from top-level sync code.

## Task

Edit `tasks.py`:

1. `fetch_two(fetch, a, b)`: run `fetch(a)` and `fetch(b)` concurrently and return `(result_a, result_b)`. With 0.2 s fetches it should take ~0.2 s.
2. `start_background(coro, registry)`: schedule `coro` as a task, keep it in the set `registry` while it runs, make it remove itself when done, and return the task.
3. `python3 tasks.py` for the demo, then `python3 check.py` until it exits 0.

## Questions

1. After `t = asyncio.create_task(work())`, when does `work()` actually start running?
2. Why does `await asyncio.create_task(fetch(a))` followed by `await asyncio.create_task(fetch(b))` take as long as two plain awaits?
3. Why must you keep a reference to a fire-and-forget task, and what does the `add_done_callback(registry.discard)` line prevent?
4. (retry) Tasks give you concurrency on a single thread. What kind of work speeds up this way, and what kind doesn't? Why?

_Updated: 2026-12-17_
