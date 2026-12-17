Your asyncio crash course is ready in `./learning/python-asyncio/`. It's six short labs, and each one has a starter file you edit and a check you run yourself.

**Labs**

| Lab | What you'll be able to do |
|---|---|
| 00-setup | Confirm your Python is new enough (health check + smoke test) |
| 01-coroutines | Write `async def`, use `await`, start async code from sync code with `asyncio.run()` (and spot the classic "forgot `await`" bug) |
| 02-tasks | Run calls concurrently with `asyncio.create_task()`; keep background tasks from being garbage-collected |
| 03-gather | Fan out with `asyncio.gather()`: results in input order, partial failures with `return_exceptions=True` |
| 04-timeouts | Deadlines with `asyncio.timeout()` on one call or a whole batch; `try/finally` cleanup that doesn't swallow cancellation |
| 05-blocking | The Flask→FastAPI trap: blocking calls inside `async def`, `asyncio.to_thread()`, and when an endpoint should be `def` vs `async def` |

Each lab README has an objective, a short concepts section that cites the official docs, the task, and 3 conceptual questions plus a spare. Reference code and the answer key are under `labs/solutions/`, out of sight. The top-level `README.md` has the TOC with mastery checks and a list of advanced topics I deliberately left out (TaskGroup, semaphores, queues, and so on). `SOURCES.md` lists the docs used: the Python asyncio "Coroutines and Tasks" and "Developing with asyncio" pages, and FastAPI's "Concurrency and async / await".

**Runtime and dependencies**

| Name | Version | Why | Status |
|---|---|---|---|
| Python | 3.11+ | `asyncio.timeout()` (3.11), `asyncio.to_thread()` (3.9) | documented minimum |
| Python | 3.12.3 | what I built and verified on | tested |
| Third-party packages | none | standard library only, no FastAPI install needed | — |

**First command**

```bash
cd learning/python-asyncio/labs/00-setup && python3 check.py
```
(then open `../01-coroutines/README.md`)

**Verification**

- Lab 00 passes on this machine: Python 3.12.3, all asyncio APIs present, smoke test ran two 0.1 s sleeps concurrently in 0.10 s. It exits 1 with a fix message for a too-old Python and for a missing asyncio API (both simulated).
- Labs 01–05: every check exits 0 on the reference solution, and 1 on the untouched starter. It also exits 1 on a classic wrong answer I wrote for each lab: forgot `await`; awaiting each task right after creating it; `as_completed` instead of `gather`; catching `CancelledError` instead of `TimeoutError`; calling a sync driver directly in `async def`.
- The checks use real timing (0.05–0.25 s sleeps). I ran every solution check 5 times in a row with no failures. On a heavily loaded machine a timing case could still fail now and then. If it does, rerun.

Whenever you want to go through it, ping me. I'll take you one module at a time, run the checks on your code, and quiz you on the questions.
