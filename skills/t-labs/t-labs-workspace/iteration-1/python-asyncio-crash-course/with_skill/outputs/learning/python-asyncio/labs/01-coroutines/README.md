# Lab 01: Coroutines

**Objective.** After this lab you can write `async def` functions, `await` other coroutines inside them, and start one from ordinary sync code with `asyncio.run()`.

**Purpose.** Every FastAPI `async def` endpoint is a coroutine function, and every async client call you make inside it (`await client.get(...)`) is awaiting another coroutine. The most common first bug is forgetting `await`, which silently hands you a coroutine object instead of the data. Source: [asyncio docs: Coroutines](https://docs.python.org/3/library/asyncio-task.html#coroutines) and [Awaitables](https://docs.python.org/3/library/asyncio-task.html#awaitables); [Developing with asyncio: Detect never-awaited coroutines](https://docs.python.org/3/library/asyncio-dev.html#detect-never-awaited-coroutines).

## Concepts (read first)

- `async def f(): ...` defines a **coroutine function**. Calling `f()` does **not** run the body. It returns a **coroutine object**, a paused computation.
- Something has to drive it. There are three ways, and this lab uses the first two:
  1. `await f()` from inside another coroutine: run it and get its return value.
  2. `asyncio.run(f())` from sync code: start an event loop, run the coroutine to the end, close the loop, return the value. This is the "entry point", the bridge from `def` to `async def`.
  3. `asyncio.create_task(f())`: schedule it to run concurrently (Lab 02).
- `await` is only allowed inside `async def`. While a coroutine is waiting (on `asyncio.sleep`, a socket, …) the event loop can run *other* coroutines. That's the whole point, and it pays off from Lab 02 on.
- `await asyncio.sleep(s)` pauses without blocking the loop. `time.sleep(s)` blocks everything (Lab 05).
- Forgetting `await` gives you a coroutine object and, later, `RuntimeWarning: coroutine '...' was never awaited`.

```python
import asyncio

async def add(a, b):
    await asyncio.sleep(0.1)
    return a + b

async def main():
    x = await add(1, 2)        # 3
    y = add(1, 2)              # <coroutine object add ...>, body never ran
    return x

print(asyncio.run(main()))     # 3, plus a "never awaited" warning for y
```

## Task

Edit `coros.py`:

1. `greet(name)`: an `async def` that awaits `asyncio.sleep(0.05)` and returns `"hello, <name>"`.
2. `load_profile(fetch, user_id)`: await `fetch(f"user:{user_id}")`, then await `fetch(f"orders:{user_id}")`, and return `{"user": ..., "orders": ...}`. `fetch` is an async function the check passes in (a fake HTTP call).
3. `profile_view(fetch, user_id)`: a **plain `def`**, like a Flask view. Run `load_profile` to completion from sync code and return its dict.
4. Try it: `python3 coros.py`. Then run the check: `python3 check.py`. Repeat until it exits 0.

Note: `asyncio.run()` can't be called while an event loop is already running. Inside FastAPI you're always already in the loop, so there you just `await`. `asyncio.run()` belongs in scripts, CLIs, and tests.

## Questions

1. What does `greet("ada")` (called without `await`) give you, and when does the body of `greet` run?
2. Why can't a plain `def` Flask view use `await`, and what do you use at that sync→async boundary instead?
3. In `load_profile`, if each `fetch` takes 0.2 s, how long does the whole call take, and why?
4. (retry) What warning does Python print when a coroutine object is created but never awaited, and what are two ways to fix the code?

_Updated: 2026-12-17_
