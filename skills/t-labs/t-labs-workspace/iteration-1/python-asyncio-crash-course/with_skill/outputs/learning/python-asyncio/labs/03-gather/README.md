# Lab 03: gather

**Objective.** After this lab you can fan out over many async calls with `asyncio.gather()`, get the results back in input order, and stop one failure from throwing away the rest.

**Purpose.** "Load 20 things at once" is the bread and butter of a FastAPI service: a batch of user records, prices from several providers, health checks of downstream services. `gather` does the create-tasks-then-await-them-all pattern from Lab 02 in one call. Its two behaviours worth knowing by heart are result order and what happens on an exception. Source: [asyncio docs: Running tasks concurrently](https://docs.python.org/3/library/asyncio-task.html#running-tasks-concurrently).

## Concepts (read first)

- `results = await asyncio.gather(aw1, aw2, aw3)` runs the awaitables concurrently (coroutines get wrapped in Tasks for you) and returns a **list**.
- **Order:** the docs say "the order of result values corresponds to the order of awaitables in `aws`", not the order they finished in. So `zip(keys, results)` always lines up.
- For a variable number of calls, unpack a generator: `await asyncio.gather(*(fetch(k) for k in keys))`. With no awaitables it returns `[]`.
- **Exceptions, default (`return_exceptions=False`):** the first exception propagates out of `await gather(...)` straight away. You lose the results of the ones that succeeded, and the docs note the others are **not cancelled**: they keep running in the background.
- **`return_exceptions=True`:** exceptions come back as values in the result list, in their slot. Check each item with `isinstance(item, Exception)`.
- Compare `asyncio.as_completed(...)`: it gives you results in the order they *finish*. Useful for "show whatever is ready first", wrong when you need results matched to inputs.

```python
results = await asyncio.gather(ok(), fails(), ok(), return_exceptions=True)
# ['fine', ValueError('boom'), 'fine']
```

## Task

Edit `fanout.py`:

1. `fetch_all(fetch, keys)`: fetch every key concurrently and return the results in the same order as `keys`.
2. `fetch_all_safe(fetch, keys)`: same fan-out, but return `{"ok": {key: result}, "failed": {key: "ExceptionClassName"}}`, so one failing key doesn't lose the others.
3. `python3 fanout.py` for the demo, then `python3 check.py` until it exits 0.

## Questions

1. Three fetches finish in the order C, A, B. In what order does `await asyncio.gather(A, B, C)` return their results?
2. With default settings, one of five gathered calls raises. What does the caller get, and what happens to the other four calls?
3. When would you pick `asyncio.as_completed` over `gather`?
4. (retry) What does `return_exceptions=True` change, and how do you tell a failed slot from a successful one in the result list?

_Updated: 2026-12-17_
