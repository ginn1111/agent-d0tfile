# Lab 04: Timeouts and cancellation

**Objective.** After this lab you can put a deadline on one call or a whole batch with `asyncio.timeout()`, fall back cleanly when it expires, and write cleanup code that still runs, without swallowing the cancellation, when your task is cancelled.

**Purpose.** In Flask you set `timeout=` on `requests.get` and move on. In async code, a timeout works by **cancelling** the task that's waiting, and cancellation is just an exception (`CancelledError`) raised at an `await`. Every FastAPI service needs deadlines on its outbound calls, and every resource you hold (a lock, a connection, a temp file) has to be released correctly when that cancellation hits. Source: [asyncio docs: Timeouts](https://docs.python.org/3/library/asyncio-task.html#timeouts), [Task cancellation](https://docs.python.org/3/library/asyncio-task.html#task-cancellation), [Running tasks concurrently](https://docs.python.org/3/library/asyncio-task.html#running-tasks-concurrently) (gather and cancellation).

## Concepts (read first)

- **`async with asyncio.timeout(seconds):`** (Python 3.11+). `async with` is the async version of `with`: same idea, but entering and leaving may await. If the block is still running when time runs out, asyncio **cancels** the current task, then converts the resulting `CancelledError` into **`TimeoutError`** as it leaves the block. So you catch `TimeoutError` *outside* the `async with`:
  ```python
  try:
      async with asyncio.timeout(2):
          data = await client_call()
  except TimeoutError:
      data = None
  ```
- Whatever was being awaited inside the block (your fetch) receives the cancellation, so it's **stopped**, not left running in the background.
- Put the timeout around `await asyncio.gather(...)` and you get one deadline for the whole batch: cancelling `gather` cancels every unfinished child (that's in the gather docs).
- `asyncio.wait_for(aw, timeout)` is the older one-call form of the same idea (it also raises `TimeoutError`). You'll see it in existing code; prefer `asyncio.timeout()` in new code.
- **Cancellation:** `task.cancel()` makes `CancelledError` get raised inside the task at its current `await`. `CancelledError` subclasses `BaseException`, **not** `Exception`, so `except Exception:` doesn't catch it. That's deliberate.
- **Cleanup rule from the docs:** use `try/finally` for cleanup and let `CancelledError` propagate. If you catch it and `return`, the task looks like it finished normally (`task.cancelled()` is `False`), and things built on cancellation, `asyncio.timeout()` included, stop working.

## Task

Edit `deadline.py`:

1. `fetch_with_timeout(fetch, key, seconds, default)`: return the fetch result, or `default` if it takes longer than `seconds`. Use `asyncio.timeout()`.
2. `fetch_all_within(fetch, keys, seconds)`: fetch all keys concurrently (input order) under one overall deadline. Return the list, or `None` on timeout.
3. `guarded(work, release)`: return `await work()` and always call `release()` exactly once, on success, on error (re-raise it), and on cancellation (stay cancelled).
4. `python3 deadline.py` for the demo, then `python3 check.py` until it exits 0.

## Questions

1. When an `asyncio.timeout(1)` block expires, what happens to the coroutine being awaited inside it, and which exception do you catch outside the block?
2. Why does `except Exception:` not catch `CancelledError`, and why is that a good thing?
3. You wrap `await asyncio.gather(a(), b(), c())` in a 0.5 s timeout and `b` and `c` are slow. What happens to `a`, `b`, and `c`?
4. (retry) A colleague writes `except asyncio.CancelledError: conn.close(); return None`. What goes wrong, and how would you rewrite it?

_Updated: 2026-12-17_
