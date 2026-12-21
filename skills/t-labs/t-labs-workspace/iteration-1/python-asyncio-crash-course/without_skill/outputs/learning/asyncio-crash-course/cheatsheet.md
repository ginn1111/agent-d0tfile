# asyncio cheatsheet (Flask → FastAPI)

## Core API on one screen

| I want to... | Code |
|---|---|
| Start async code from a script | `asyncio.run(main())`, once, at the top. **Never** inside a FastAPI handler. |
| Wait for one thing | `x = await coro()` |
| Run things concurrently, get results in order | `a, b = await asyncio.gather(f(), g())` |
| Same, keep partial results on error | `await asyncio.gather(*coros, return_exceptions=True)` |
| Same, cancel everything if one fails | `async with asyncio.TaskGroup() as tg: t = tg.create_task(f())` → `t.result()` |
| Start something now, await it later | `t = asyncio.create_task(f())` … `await t` (keep the reference!) |
| Cancel a task | `t.cancel()`; then `await t` raises `CancelledError` |
| Cap concurrency | `sem = asyncio.Semaphore(10)`; `async with sem: await f()` |
| Timeout around a block | `async with asyncio.timeout(2): ...` → `TimeoutError` outside |
| Timeout around one awaitable | `await asyncio.wait_for(f(), timeout=2)` |
| First one to finish wins | `done, pending = await asyncio.wait(tasks, return_when=FIRST_COMPLETED)`, then cancel `pending` |
| Partial results by a deadline | `done, pending = await asyncio.wait(tasks, timeout=2)` (doesn't raise or cancel) |
| Call a blocking sync function | `await asyncio.to_thread(fn, *args)` |
| Let others run during a CPU loop | `await asyncio.sleep(0)` every N iterations |
| Find blocking calls / unawaited coros | `PYTHONASYNCIODEBUG=1` or `asyncio.run(main(), debug=True)` |

## Flask habit → FastAPI equivalent

| In Flask you'd write | In an `async def` FastAPI endpoint |
|---|---|
| `requests.get(url, timeout=5)` | `async with httpx.AsyncClient() as c: await c.get(url, timeout=5)` (better: one shared client for the app) |
| `time.sleep(1)` | `await asyncio.sleep(1)` |
| `psycopg2` / sync SQLAlchemy `Session` | `asyncpg`, or SQLAlchemy `create_async_engine` + `AsyncSession` |
| `boto3` | `aioboto3`, or `await asyncio.to_thread(s3.get_object, ...)` |
| Loop over N upstream calls | `await asyncio.gather(*...)` with a `Semaphore` |
| Celery/thread for "after the response" | FastAPI `BackgroundTasks` (small jobs) or a real queue |
| Sync view you don't want to rewrite yet | Keep it as a **plain `def`** endpoint: FastAPI runs it in a threadpool |

## Mistakes reviewers catch most often

1. **Blocking call in `async def`** (`requests`, `time.sleep`, sync DB). Freezes every request in the worker.
2. **Forgot `await`.** You get a coroutine object, the work never runs, and you see "coroutine ... was never awaited".
3. **Sequential awaits in a loop** where the calls are independent. Use `gather`.
4. **Unbounded `gather`** over a big list. Add a `Semaphore`.
5. **Fire-and-forget `create_task` with no reference.** It can be garbage-collected, and its exceptions vanish.
6. **Swallowing `CancelledError`** (`except Exception` is fine since 3.8, but bare `except:` or
   `except BaseException:` without re-raise breaks timeouts and shutdown). Clean up in `finally`.
7. **Calling `asyncio.run()` inside running async code.** `RuntimeError: asyncio.run() cannot be called from a running event loop`.
8. **Expecting `gather` to cancel siblings on error.** It doesn't; `TaskGroup` does.

## Answers to the self-check in README

1. A coroutine object. Nothing runs; on garbage collection Python warns "coroutine 'fetch_user' was never awaited".
2. Sequential awaits when `b` needs `a`'s result (or ordering matters); `gather` when they're independent.
   Then the total time is the slowest call, not the sum.
3. The loop only keeps a weak reference, so the task may be garbage-collected before finishing,
   and if it raises, the error is only logged ("Task exception was never retrieved").
4. `gather` raises the first exception right away; the other tasks **keep running**, unobserved.
   `TaskGroup` cancels the others, waits for them, and raises an `ExceptionGroup`.
5. Inside: `CancelledError` at the current `await`. Outside the `async with`: `TimeoutError`.
6. The event loop thread is blocked for the duration of the request, so **every** concurrent request
   in that worker stalls (not just this one). Fixes: use an async client (`httpx.AsyncClient`), or
   `await asyncio.to_thread(requests.get, ...)`, or make the endpoint a plain `def`.
