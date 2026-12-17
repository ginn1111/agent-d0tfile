# Lab 5: blocking the loop, `to_thread`, and FastAPI `def` vs `async def`

Concepts: [concepts.md §6](../../concepts.md#6-sync-code-in-an-async-world-where-flask-habits-bite).
Time: ~30 min.

```bash
python3 labs/lab05_blocking/check.py
```

Every check here runs a **ticker** task next to your code: a coroutine that just counts
how often it gets to run. If your code blocks the loop, the ticker starves and the check
fails. That's exactly what happens to *other users' requests* in a FastAPI worker.

Provided: `legacy_sync_call(x)`, a sync function that blocks for `DELAY` seconds
(stand-in for `requests.get`, a `psycopg2` query, `boto3`, ...).

## Exercises

1. **`call_legacy_concurrently(xs)`**: call `legacy_sync_call` for every x without
   blocking the loop, all overlapping: total ~`DELAY`, results in order.
   Hint: `asyncio.to_thread`.
2. **Bug hunt: `handle_order(order_id)`**: this "endpoint" was ported straight from
   Flask. It returns the right answer but freezes the loop for its whole duration. Fix it
   so the ticker keeps running. Keep the same return value. (Two separate problems in it.)
3. **`sum_squares_cooperative(n, chunk)`**: a CPU-bound loop (sum of `i*i` for
   `i in range(n)`). You can't make it non-blocking with `await` alone, but you can stop it
   from hogging the loop: give control back every `chunk` iterations with `await asyncio.sleep(0)`.
   (For really heavy CPU work, use a process pool. This exercise shows the yield mechanism.)

## Optional: see it in a real FastAPI app (not checked, needs installs)

`fastapi_demo.py` (in this folder) has four endpoints that each wait 1 second, written
the four possible ways (`def`/`async def` × blocking/non-blocking sleep). To try it:

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install fastapi uvicorn
uvicorn fastapi_demo:app --app-dir labs/lab05_blocking
# in another terminal, fire 5 concurrent requests at one endpoint and time it:
time (for i in 1 2 3 4 5; do curl -s localhost:8000/async-blocking & done; wait)
```

Do it for each of the four endpoints. Predict the times first. Only one of them takes ~5 s.
Which one, and why?
