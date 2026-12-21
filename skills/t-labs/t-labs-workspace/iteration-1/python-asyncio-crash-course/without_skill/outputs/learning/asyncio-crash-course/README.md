# Python asyncio crash course (for sync Flask developers)

Goal: be comfortable reading and writing `async` code in a FastAPI service.
You should finish able to explain, and write from scratch:

- what a **coroutine** is, and why calling one does nothing until you `await` it
- what the **event loop** does, and why one blocking call freezes every request
- **tasks**: how to run things concurrently, and how to cancel them
- **gather** (and `TaskGroup`): fan out N calls, collect results, handle errors, limit concurrency
- **timeouts**: `asyncio.timeout`, `wait_for`, retries, "first replica wins"
- how sync code fits in: `asyncio.to_thread`, and FastAPI's `def` vs `async def`

Time budget: roughly 3–4 hours total. Each lab is 20–40 minutes.

## Requirements

- Python **3.11+** (labs use `asyncio.timeout` and `asyncio.TaskGroup`). Tested on 3.12.
- Nothing to install. Standard library only. No FastAPI needed for the labs.

Check: `python3 --version`

## How to work through it

1. Read [`concepts.md`](concepts.md) section by section. Each section ends by pointing at a lab.
2. For each lab, read its `README.md`, then edit `exercise.py` until the checker is green:

   ```bash
   cd learning/asyncio-crash-course
   python3 labs/lab01_coroutines/check.py          # checks your exercise.py
   python3 labs/lab01_coroutines/check.py -v       # same, with full tracebacks
   python3 labs/lab01_coroutines/check.py --solution   # checks the reference solution
   ```

   Every case prints `PASS`, `FAIL` (with the reason), or `TODO` (not implemented yet).
   The checkers time your code, so "it returns the right value" isn't enough: if it
   is sequential where it should be concurrent, it fails.
3. Only open `solution.py` after you're green, or after you've been stuck for 10+ minutes.
   Compare: the solutions have comments explaining *why*.

## Roadmap

| # | Lab | Concepts | Section in concepts.md |
|---|-----|----------|------------------------|
| 1 | [`lab01_coroutines`](labs/lab01_coroutines/) | `async def`, `await`, `asyncio.run`, the "forgot to await" bug | 1–2 |
| 2 | [`lab02_tasks`](labs/lab02_tasks/) | `create_task`, concurrency vs sequential, cancellation | 3 |
| 3 | [`lab03_gather`](labs/lab03_gather/) | `gather`, `return_exceptions`, `Semaphore`, `TaskGroup` | 4 |
| 4 | [`lab04_timeouts`](labs/lab04_timeouts/) | `asyncio.timeout`, `wait_for`, retries, `asyncio.wait(FIRST_COMPLETED)` | 5 |
| 5 | [`lab05_blocking`](labs/lab05_blocking/) | blocking the loop, `asyncio.to_thread`, FastAPI `def` vs `async def` | 6 |

After lab 5, read [`cheatsheet.md`](cheatsheet.md): a one-page Flask→FastAPI translation table
and the mistakes reviewers most often catch.

## Self-check: are you done?

You've got the fundamentals if you can answer these without looking:

1. What does `fetch_user(1)` return if `fetch_user` is `async def`? What happens if you never await it?
2. `await a(); await b()` vs `await asyncio.gather(a(), b())`: when is each right?
3. You `create_task(...)` and never keep a reference. What can go wrong?
4. With `gather(..., return_exceptions=False)`, one call raises. What happens to the others? How is `TaskGroup` different?
5. A timeout fires inside `async with asyncio.timeout(1):`. What exception does the inner code see, and what does the outer code see?
6. Someone puts `requests.get(...)` inside an `async def` FastAPI endpoint. What breaks, for whom, and what are two fixes?

Answers are at the bottom of [`cheatsheet.md`](cheatsheet.md).

## Official references

- asyncio docs (index): https://docs.python.org/3/library/asyncio.html
- Coroutines and Tasks (the most important page): https://docs.python.org/3/library/asyncio-task.html
- Developing with asyncio (debug mode, blocking calls): https://docs.python.org/3/library/asyncio-dev.html
- FastAPI, "Concurrency and async / await": https://fastapi.tiangolo.com/async/
