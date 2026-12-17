# Python asyncio crash course (for Flask developers moving to FastAPI)

**Assumed prior knowledge:** comfortable with everyday sync Python (functions, exceptions, `try/finally`, `with` blocks) and Flask-style request handlers. No asyncio experience needed.

**Runtime:** Python 3.11+ (built and verified on CPython 3.12.3). Standard library only. Nothing to install.

**How to use this:** work through the modules in order. For each one, read the lab README, edit the one starter file, and run `python3 check.py` inside the lab folder until it passes. Then answer the questions at the end of the README. Move on only when you've passed the mastery check. Reference solutions and answers are in `labs/solutions/`. Don't open them until you've passed, or been stuck for a while.

First command:

```bash
cd labs/00-setup && cat README.md
```

## Table of contents

| # | Module | Objective: after this you can… | Source sections | Mastery check |
|---|---|---|---|---|
| 00 | [Setup](labs/00-setup/README.md) | run every lab, knowing your Python is new enough | asyncio-task: [Timeouts](https://docs.python.org/3/library/asyncio-task.html#timeouts) (3.11 requirement) | `python3 check.py` in `labs/00-setup` prints `All good.` and exits 0 |
| 01 | [Coroutines](labs/01-coroutines/README.md) | write `async def` functions, `await` other coroutines inside them, and start one from sync code with `asyncio.run()` | asyncio-task: [Coroutines](https://docs.python.org/3/library/asyncio-task.html#coroutines), [Awaitables](https://docs.python.org/3/library/asyncio-task.html#awaitables); asyncio-dev: [never-awaited coroutines](https://docs.python.org/3/library/asyncio-dev.html#detect-never-awaited-coroutines) | Lab 01 check exits 0, **and** 2 of 3 questions right (spare on a miss) |
| 02 | [Tasks](labs/02-tasks/README.md) | run coroutines concurrently with `asyncio.create_task()`, and start background tasks that won't be garbage-collected | asyncio-task: [Creating tasks](https://docs.python.org/3/library/asyncio-task.html#creating-tasks), [Task object](https://docs.python.org/3/library/asyncio-task.html#task-object) | Lab 02 check exits 0 (including the timing case), **and** 2 of 3 questions right |
| 03 | [gather](labs/03-gather/README.md) | fan out with `asyncio.gather()`, get results in input order, and survive partial failure with `return_exceptions=True` | asyncio-task: [Running tasks concurrently](https://docs.python.org/3/library/asyncio-task.html#running-tasks-concurrently) | Lab 03 check exits 0, **and** 2 of 3 questions right |
| 04 | [Timeouts and cancellation](labs/04-timeouts/README.md) | put a deadline on one call or a batch with `asyncio.timeout()`, and write cleanup that runs on cancellation without swallowing it | asyncio-task: [Timeouts](https://docs.python.org/3/library/asyncio-task.html#timeouts), [Task cancellation](https://docs.python.org/3/library/asyncio-task.html#task-cancellation) | Lab 04 check exits 0, **and** 2 of 3 questions right |
| 05 | [Blocking code and the FastAPI bridge](labs/05-blocking/README.md) | spot blocking calls in `async def`, move them off the loop with `asyncio.to_thread()`, and choose `def` vs `async def` for a FastAPI endpoint | asyncio-dev: [Running blocking code](https://docs.python.org/3/library/asyncio-dev.html#running-blocking-code); asyncio-task: [Running in threads](https://docs.python.org/3/library/asyncio-task.html#running-in-threads); FastAPI: [Concurrency and async / await](https://fastapi.tiangolo.com/async/) | Lab 05 check exits 0 (heartbeat keeps ticking), **and** 2 of 3 questions right |

On a failed mastery check: reread the "Concepts" section, fix the code until the check passes, and answer the spare question marked "(retry)" in that lab.

## Advanced (not covered)

These are real and useful, but you don't need them to write everyday FastAPI code. Look them up once the basics feel natural:

- `asyncio.TaskGroup` (3.11+): structured concurrency, where one failure cancels the siblings and errors come as an `ExceptionGroup`. The natural next step after `gather`.
- `asyncio.shield()`: protecting a call from cancellation.
- `asyncio.wait()` with `FIRST_COMPLETED`/`FIRST_EXCEPTION`, `timeout_at()`, rescheduling a timeout.
- Synchronisation primitives: `Lock`, `Semaphore` (limit concurrency to N), `Event`, `Queue` (producer/consumer).
- Writing your own async context managers and async iterators/generators (`async with`, `async for`, `__aenter__`, `__aiter__`).
- Process pools (`loop.run_in_executor` with `ProcessPoolExecutor`) for CPU-bound work. Free-threaded Python.
- Event loop internals and low-level APIs: Futures, `call_soon`, transports and protocols, eager task factories, `uvloop`.
- `contextvars` propagation across tasks and threads.
- Debug mode (`PYTHONASYNCIODEBUG=1`, `asyncio.run(debug=True)`) and slow-callback logging.
- Testing async code (`pytest-asyncio`, `anyio`), and running async code from threads (`run_coroutine_threadsafe`).
- FastAPI specifics: async dependencies, lifespan events, `BackgroundTasks`, async DB drivers and ORMs.

_Updated: 2026-12-17_
