# Lab 05: Blocking code and the FastAPI bridge

**Objective.** After this lab you can spot a blocking call inside `async def`, move it to a worker thread with `asyncio.to_thread()`, and decide whether a FastAPI endpoint should be `def` or `async def`.

**Purpose.** This is the bug Flask developers bring to FastAPI. Under Flask, each request has its own thread, so `time.sleep`, `requests.get`, or a sync DB driver only stalls that one request. Under asyncio, **one thread runs every coroutine**. A blocking call inside `async def` freezes *all* in-flight requests until it returns. Sources: [Developing with asyncio: Running blocking code](https://docs.python.org/3/library/asyncio-dev.html#running-blocking-code), [asyncio docs: Running in threads](https://docs.python.org/3/library/asyncio-task.html#running-in-threads), [FastAPI: Concurrency and async / await](https://fastapi.tiangolo.com/async/).

## Concepts (read first)

- **Blocking** = the call doesn't return until the work is done, and never gives the event loop a turn: `time.sleep`, `requests`, `psycopg2`, most file I/O, heavy CPU loops. From the asyncio docs: "Blocking (CPU-bound) code should not be called directly … if a function performs a CPU-intensive calculation for 1 second, all concurrent asyncio Tasks and IO operations would be delayed by 1 second."
- **The fix for blocking I/O:** `result = await asyncio.to_thread(fn, *args)` (3.9+). It runs `fn` in a worker thread and awaits the result, so the loop stays free. It combines with everything you know: `gather`, `asyncio.timeout`, tasks.
- `to_thread` is meant for I/O-bound work. CPU-heavy work in a thread still competes for the GIL and can slow the loop (see "Advanced (not covered)" in the course README for process pools).
- **The better fix, when one exists:** use an async library (`httpx.AsyncClient`, `asyncpg`, …) and `await` it directly.

### Mapping it to FastAPI (from the FastAPI docs)

| You write | FastAPI does | Use it when |
|---|---|---|
| `async def endpoint():` | runs it **on the event loop** | everything inside is `await`-able (async clients) or quick, non-blocking code |
| `def endpoint():` | runs it **in a threadpool** and awaits it, so blocking is OK | the endpoint uses sync/blocking libraries (most classic DB drivers) |
| `async def` + one sync call | the sync call blocks the loop: **the bug** | never. Wrap it in `await asyncio.to_thread(...)`, or make the endpoint `def` |

The FastAPI docs' rule of thumb: "If you just don't know, use normal `def`." You can mix both kinds of endpoint in one app.

## Task

Edit `bridge.py`:

1. `run_blocking(fn, *args)`: call the sync, blocking `fn(*args)` without freezing the loop, and return its result.
2. `handle_request(user_id, db, fetch)`: `db.get(...)` is a blocking sync driver call, `fetch(...)` is an async call. Run both at the same time without blocking the loop, and return `{"user": ..., "orders": ...}`.
3. `python3 bridge.py` for the demo, then `python3 check.py` until it exits 0. The check runs a "heartbeat" coroutine alongside your code. If you block the loop, the heartbeat stops ticking and you'll see it.

## Questions

1. Why does `time.sleep(1)` inside one Flask view not hurt other requests, while the same line inside a FastAPI `async def` endpoint does?
2. Your `async def` endpoint calls a sync `requests.get(url)`. Give two different fixes.
3. Which runs in a threadpool in FastAPI, a `def` endpoint or an `async def` endpoint? What does that mean for blocking calls in each?
4. (retry) A teammate "fixes" a slow endpoint by changing `def` to `async def` while it still calls a sync DB driver. What happens under load, and why?

_Updated: 2026-12-17_
