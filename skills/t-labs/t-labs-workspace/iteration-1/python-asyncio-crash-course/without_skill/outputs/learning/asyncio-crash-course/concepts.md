# asyncio concepts, from a Flask developer's point of view

Read one section, do its lab, come back. Snippets that end in `asyncio.run(main())`
are complete programs: paste into a file and `python3 file.py`. Shorter snippets are
fragments meant to live inside an `async def`.

---

## 0. The mental model: one waiter, many tables

In sync Flask (under gunicorn, say) **each request gets its own thread or
process**. When your view calls `requests.get(...)` and waits 200 ms for an
upstream, that thread just sits there. Need more throughput? Add more workers.

asyncio flips this: **one thread runs many requests**, by switching between
them *only at the points where they would otherwise wait*. The thing doing the
switching is the **event loop**. Think of a single waiter serving many tables:
they take an order, hand it to the kitchen, and serve another table instead of
standing at the kitchen door.

Two consequences matter for everything below:

1. **Switching only happens at `await`.** Between two `await`s, your code has the
   thread to itself. No locks needed for simple shared state, but also:
2. **If you block without `await`ing (e.g. `time.sleep`, `requests.get`, a sync DB
   driver, a big CPU loop), the waiter is stuck at one table and *every* request
   in that process stalls.** This is the #1 bug in new FastAPI code. Lab 5 is about it.

asyncio gives concurrency for **I/O-bound** work (network, DB, disk waits).
It does not make CPU-bound work faster; that's still threads/processes.

---

## 1. Coroutines: `async def` and `await`

```python
import asyncio

async def fetch_user(user_id: int) -> dict:
    await asyncio.sleep(0.1)          # stand-in for a network call
    return {"id": user_id}

async def main():
    user = await fetch_user(1)        # run it, wait for the result
    print(user)

asyncio.run(main())
```

- `async def` defines a **coroutine function**. Calling it **does not run the body**.
  It returns a **coroutine object**, a paused computation:

  ```python
  c = fetch_user(1)
  print(c)            # <coroutine object fetch_user at 0x...>
  ```

  If nobody ever awaits it, Python warns `RuntimeWarning: coroutine 'fetch_user' was never awaited`.
  This is the classic "forgot to `await`" bug: you get a coroutine object where you expected a dict,
  and the side effect (the DB write, the HTTP call) never happens.

- `await x` means: "run `x`; if it has to wait, let the event loop do other things; give me the result when it's done."
- You can only use `await` **inside** an `async def`. Async is "contagious": a
  function that awaits must itself be async, and so must its caller, all the way up.
- At the very top, something has to start the loop. In a script that's
  **`asyncio.run(main())`**: it creates a loop, runs `main()` to completion, and closes the loop.
  In FastAPI, **the framework (uvicorn) owns the loop**: you never call `asyncio.run` in a
  request handler; you just write `async def` endpoints and FastAPI awaits them.

**Key point:** `await` by itself is *sequential*. This takes 0.3 s, not 0.1 s:

```python
async def main():
    a = await fetch_user(1)
    b = await fetch_user(2)
    c = await fetch_user(3)
```

Each `await` waits for the previous one to finish. `async` doesn't mean "parallel".
To overlap waits you need tasks (section 3) or gather (section 4).

→ **Do [lab 1](labs/lab01_coroutines/).**

---

## 2. What the event loop actually does (enough to debug)

A rough model:

```
loop:
    pick a task that is ready to run
    run it until it hits an `await` on something not ready yet (a socket, a timer)
    park it; register "wake me when that's ready"
    repeat
```

So `await asyncio.sleep(0.1)` means "park me, wake me in 100 ms." While parked,
other tasks run. `time.sleep(0.1)` instead **holds the thread**: the loop cannot
pick anything else. Same for any sync I/O library.

`await asyncio.sleep(0)` is a special case: "yield to the loop once, then come back."
Useful in tests and to break up long CPU loops.

**Debug mode** reports slow callbacks (anything holding the loop > 100 ms) and
never-awaited coroutines with a traceback:

```bash
PYTHONASYNCIODEBUG=1 python3 app.py
# or: asyncio.run(main(), debug=True)
```

---

## 3. Tasks: actually running things concurrently

A **task** wraps a coroutine and **schedules it on the loop right away**. It
starts running at the next `await` point, whether or not you await the task yet.

```python
async def main():
    t1 = asyncio.create_task(fetch_user(1))   # starts now (well, at the next await)
    t2 = asyncio.create_task(fetch_user(2))
    t3 = asyncio.create_task(fetch_user(3))
    a = await t1          # ~0.1 s
    b = await t2          # already done, returns immediately
    c = await t3          # already done
    # total ~0.1 s, not 0.3 s
```

Compare with section 1: same three calls, but by turning them into tasks *before*
awaiting any of them, the waits overlap.

Things to know about tasks:

- **Keep a reference.** The loop only holds a *weak* reference to tasks. A
  "fire-and-forget" `asyncio.create_task(send_email())` with no variable can be
  garbage-collected mid-flight. Store it (a set, a TaskGroup, an attribute).
  In FastAPI, use `BackgroundTasks` for after-response work instead of bare tasks.
- **Exceptions are stored in the task** and re-raised when you `await` it. A task
  that fails and is never awaited logs "Task exception was never retrieved", and
  the error is otherwise silent.
- **Cancellation:** `task.cancel()` asks the task to stop. At its current (or next)
  `await`, an `asyncio.CancelledError` is raised *inside* the task. Awaiting a
  cancelled task raises `CancelledError` in the awaiter.

  ```python
  t = asyncio.create_task(asyncio.sleep(10))
  await asyncio.sleep(0)    # let it start
  t.cancel()
  try:
      await t
  except asyncio.CancelledError:
      print("cancelled:", t.cancelled())   # True
  ```

  You may catch `CancelledError` inside a task to clean up (close a connection, etc.),
  but **re-raise it** afterwards. Swallowing it breaks timeouts and TaskGroups,
  which rely on cancellation. Prefer `try/finally` for cleanup.

  When a client disconnects or a timeout fires in a FastAPI app, this is the
  mechanism that stops your handler, so cleanup belongs in `finally`.

→ **Do [lab 2](labs/lab02_tasks/).**

---

## 4. gather and TaskGroup: fan-out / fan-in

### `asyncio.gather`

```python
users = await asyncio.gather(fetch_user(1), fetch_user(2), fetch_user(3))
# or from a list:
users = await asyncio.gather(*(fetch_user(i) for i in ids))
```

- Wraps each coroutine in a task, runs them concurrently, and returns results
  **in the same order you passed them** (not completion order).
- **Error handling, default (`return_exceptions=False`):** the first exception is
  raised from `gather` immediately. **The other tasks are NOT cancelled**; they keep
  running in the background, and their results/errors are lost. This surprises people.
- **`return_exceptions=True`:** never raises; exceptions come back as values in the
  result list. You then sort results from errors with `isinstance(r, Exception)`.

### `asyncio.TaskGroup` (3.11+): the safer default for new code

```python
async with asyncio.TaskGroup() as tg:
    t1 = tg.create_task(fetch_user(1))
    t2 = tg.create_task(fetch_user(2))
# leaving the block waits for all tasks
print(t1.result(), t2.result())
```

- If any task fails, **the rest are cancelled**, and the block raises an
  **`ExceptionGroup`** with the failure(s). Catch with `except* ValueError:`.
- No orphaned background tasks. This is called "structured concurrency".

Rule of thumb: **TaskGroup when one failure should abort the whole operation;
`gather(return_exceptions=True)` when you want partial results.**

### Limiting concurrency: `asyncio.Semaphore`

`gather` over 10,000 IDs fires 10,000 requests at once, which is how you get
rate-limited or exhaust a connection pool. Cap it:

```python
sem = asyncio.Semaphore(10)

async def limited(i):
    async with sem:              # at most 10 inside this block at a time
        return await fetch_user(i)

users = await asyncio.gather(*(limited(i) for i in ids))
```

→ **Do [lab 3](labs/lab03_gather/).**

---

## 5. Timeouts

In sync code you pass `timeout=` to `requests`. In asyncio you can put a timeout
around **any** block of awaits.

### `asyncio.timeout` (3.11+)

```python
try:
    async with asyncio.timeout(2.0):
        user = await fetch_user(1)
        orders = await fetch_orders(user)    # the 2 s budget covers both
except TimeoutError:
    ...  # fall back, return 504, etc.
```

How it works: when the deadline passes, the current `await` inside the block gets a
`CancelledError` (the cancellation machinery from section 3). On exiting the block, the
context manager converts that into **`TimeoutError`** for the code outside.
(Since 3.11, `asyncio.TimeoutError` is just an alias of the builtin `TimeoutError`.)

### `asyncio.wait_for` (any version)

```python
user = await asyncio.wait_for(fetch_user(1), timeout=2.0)   # raises TimeoutError
```

Same idea, for a single awaitable. You'll see it a lot in older code.

### Patterns you'll actually use

- **Retry with per-attempt timeout:** loop N times, each attempt wrapped in `asyncio.timeout`.
- **First responder wins:** start the same request against several replicas, take whichever
  finishes first, **cancel the rest**:

  ```python
  tasks = [asyncio.create_task(f()) for f in fetchers]
  done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
  for t in pending:
      t.cancel()
  result = done.pop().result()
  ```

  `asyncio.wait` returns `(done, pending)` sets and, unlike `wait_for`, does not cancel anything
  for you and does not raise on timeout.

- **Overall deadline over a batch:** `async with asyncio.timeout(x): await asyncio.gather(...)`.

→ **Do [lab 4](labs/lab04_timeouts/).**

---

## 6. Sync code in an async world (where Flask habits bite)

### The blocking problem, demonstrated

```python
import asyncio, time

async def bad():
    time.sleep(1)            # blocks the whole loop

async def good():
    await asyncio.sleep(1)   # parks only this coroutine

async def main():
    t = time.perf_counter()
    await asyncio.gather(bad(), bad(), bad())
    print("bad: ", round(time.perf_counter() - t, 1))   # ~3.0
    t = time.perf_counter()
    await asyncio.gather(good(), good(), good())
    print("good:", round(time.perf_counter() - t, 1))   # ~1.0

asyncio.run(main())
```

Common blockers you'll bring over from Flask: `requests`, `time.sleep`,
`psycopg2`/sync SQLAlchemy sessions, `boto3`, `open().read()` on big files,
`subprocess.run`, heavy JSON/CPU work.

### Fixes, in order of preference

1. **Use an async library**: `httpx.AsyncClient` (or `aiohttp`) instead of `requests`,
   `asyncpg` / SQLAlchemy async engine instead of `psycopg2`, `aioboto3`, etc.
2. **Push the sync call to a thread**: `await asyncio.to_thread(sync_fn, arg1, arg2)`.
   The loop stays free while a worker thread blocks. Good for the odd legacy call.
3. **CPU-heavy work**: `loop.run_in_executor(ProcessPoolExecutor(), fn, ...)`, or a job queue.

### FastAPI: `def` vs `async def` endpoints

FastAPI handles both, differently:

| You write | FastAPI does | Safe to call blocking code inside? |
|-----------|--------------|-------------------------------------|
| `async def endpoint():` | runs it **on the event loop** | **No.** Blocking stalls every request in the worker. Only `await` async libraries. |
| `def endpoint():` | runs it **in a threadpool** (like Flask) | Yes, it's effectively a Flask view. But you can't `await` in it. |

So when porting a Flask view that uses sync libraries, a plain `def` endpoint is
a correct first step. Switch to `async def` when the libraries it calls are async.
The worst combination is `async def` + sync I/O. (The same `def`/`async def` rule
applies to FastAPI dependencies.)

→ **Do [lab 5](labs/lab05_blocking/)**, then read [`cheatsheet.md`](cheatsheet.md).
