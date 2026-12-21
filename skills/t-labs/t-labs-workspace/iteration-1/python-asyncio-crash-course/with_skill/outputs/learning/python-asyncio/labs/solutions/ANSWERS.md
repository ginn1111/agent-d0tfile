# Answer key: conceptual questions

Answers to the questions at the end of each lab README. Question 4 in each lab is the spare, used when a learner misses one of 1–3.

## Lab 01: Coroutines

1. A **coroutine object**. Calling an `async def` function doesn't run any of its body. The body runs only when the coroutine is driven: awaited, passed to `asyncio.run()`, or wrapped in a task.
2. `await` is only valid inside `async def`; in a plain `def` it's a syntax error. At the sync→async boundary you call `asyncio.run(coro)`, which starts an event loop, runs the coroutine to completion, and returns its value. (In FastAPI you never need this: you're already inside the loop, so you just `await`.)
3. About **0.4 s**. Each `await` waits for its fetch to finish before the next line runs, so the times add up. `await` alone doesn't create concurrency. That's what tasks are for (Lab 02).
4. (retry) `RuntimeWarning: coroutine '...' was never awaited`. Fix it by `await`ing the coroutine, or by scheduling it with `asyncio.create_task(...)` (and keeping a reference to the task).

## Lab 02: Tasks

1. It's scheduled immediately but **starts at the next point where the current coroutine yields to the event loop**, i.e. the next `await` that actually waits (such as `await asyncio.sleep(...)` or awaiting another task). It runs whether or not you ever await it.
2. Each line waits for its task to finish before the next task is even created, so only one is in flight at a time. Concurrency needs all tasks created *before* you await any of them.
3. The event loop holds only a **weak reference** to tasks, so a task with no other reference can be garbage-collected before it finishes (the docs warn about this). The done-callback removes the finished task from the set, so the set doesn't grow forever (a memory leak) while still holding running tasks.
4. (retry) **I/O-bound** waiting (network calls, sleeps, DB round-trips through async drivers) speeds up, because while one task waits, the single thread runs others. **CPU-bound** work doesn't, because only one task runs Python code at any moment and there's no waiting to overlap.

## Lab 03: gather

1. **A, B, C**, the order you passed them in, regardless of finish order.
2. The caller's `await gather(...)` raises that first exception right away, and the other results are lost to the caller. The other four calls are **not cancelled**. They keep running to completion in the background.
3. When you want to handle each result **as soon as it's ready** (show partial results, react to the fastest responder), and you don't need results lined up with inputs.
4. (retry) Exceptions are **returned in the result list** in their slot instead of being raised, so every call's outcome is kept. Tell them apart with `isinstance(item, Exception)` (or `BaseException`).

## Lab 04: Timeouts and cancellation

1. The awaited coroutine gets **cancelled**: `CancelledError` is raised inside it at its current `await`, so it stops. `asyncio.timeout()` converts that into **`TimeoutError`**, which you catch *outside* the `async with` block.
2. `CancelledError` inherits from `BaseException`, not `Exception`. That's good because generic error handling (`except Exception: log and continue`) can't accidentally swallow a cancellation, which would break timeouts and shutdown.
3. Cancelling the timed-out `gather` cancels every child that hasn't finished: `b` and `c` are cancelled. If `a` already finished, its result is simply discarded. The caller gets `TimeoutError`.
4. (retry) Returning from the `except CancelledError` **swallows the cancellation**: the task looks like it completed normally, so `asyncio.timeout()`, `task.cancel()` callers, and shutdown logic think the work finished and may wait forever or misbehave. Rewrite as `try: ... finally: conn.close()` (or catch, close, and `raise`).

## Lab 05: Blocking code and the FastAPI bridge

1. Flask (under a typical WSGI server) gives each request its **own thread or process**, so a sleeping thread stalls only its own request. In FastAPI, `async def` endpoints all run on **one event-loop thread**, so `time.sleep(1)` freezes every in-flight request for that second.
2. Any two of: (a) switch to an async client (`httpx.AsyncClient`) and `await` it; (b) wrap the call, `await asyncio.to_thread(requests.get, url)`; (c) make the endpoint a plain `def`, so FastAPI runs it in its threadpool.
3. A **`def`** endpoint runs in FastAPI's threadpool, so blocking calls are fine there (they block a worker thread, not the loop). An **`async def`** endpoint runs on the event loop, so it must only `await` non-blocking calls. Blocking calls there stall the whole server.
4. (retry) The sync driver call now runs **on the event loop thread**, so every DB query blocks all other requests while it runs. Under load, latency climbs for everyone and throughput can drop below the old `def` version, which at least ran on threadpool workers. Fix: keep it `def`, use `asyncio.to_thread`, or switch to an async driver.

_Updated: 2026-12-17_
