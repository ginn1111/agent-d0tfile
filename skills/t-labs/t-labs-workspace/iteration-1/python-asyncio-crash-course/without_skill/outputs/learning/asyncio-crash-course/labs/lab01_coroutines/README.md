# Lab 1: coroutines, `await`, `asyncio.run`

Concepts: [concepts.md §1–2](../../concepts.md#1-coroutines-async-def-and-await).
Time: ~20 min.

Edit `exercise.py`. Run the checker from the course root:

```bash
python3 labs/lab01_coroutines/check.py
```

## Exercises

1. **`fetch_user(user_id)`**: write a coroutine that simulates a network call by
   awaiting `asyncio.sleep(DELAY)`, then returns `{"id": user_id, "name": f"user-{user_id}"}`.
   The checker also verifies it's really `async def`, and that it doesn't block the loop.
2. **`fetch_users_sequential(ids)`**: await `fetch_user` for each id, one after another,
   and return the list of users in order. Yes, this one is *meant* to be slow:
   the checker confirms it takes about `len(ids) * DELAY`. Lab 2 makes it fast.
3. **`load_users(ids)`**: a plain (sync) `def`, like a CLI script or a Flask view,
   that needs the users. Bridge into async with `asyncio.run`.
4. **Bug hunt: `get_display_name(user_id)`**: the provided code has the classic
   "forgot to await" bug. Run the checker first and read the error, then fix it.

## Try this too (not checked)

In a Python REPL:

```python
import asyncio
from exercise import fetch_user   # run from inside this folder
c = fetch_user(1)
print(type(c))          # what is it?
del c                   # what warning do you get?
print(asyncio.run(fetch_user(1)))
```

Then predict, before running: what does `PYTHONASYNCIODEBUG=1 python3 -c "..."` add to the warning?
