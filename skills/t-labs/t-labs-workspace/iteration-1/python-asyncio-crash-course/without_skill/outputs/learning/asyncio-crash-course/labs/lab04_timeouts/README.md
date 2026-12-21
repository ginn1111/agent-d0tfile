# Lab 4: timeouts, retries, racing, deadlines

Concepts: [concepts.md §5](../../concepts.md#5-timeouts).
Time: ~40 min.

```bash
python3 labs/lab04_timeouts/check.py
```

In this lab, a "fetch" is usually a **zero-argument coroutine function**: you call
`fetch()` to get a fresh coroutine each time. (A coroutine object can only be awaited
once, so retries need a *factory*, not a coroutine.)

## Exercises

1. **`fetch_with_timeout(fetch, seconds)`**: return `await fetch()`'s result, or `None`
   if it takes longer than `seconds`. Use `asyncio.timeout` (or `asyncio.wait_for`; try both).
2. **`fetch_with_retry(fetch, attempts, per_try_timeout)`**: try up to `attempts` times,
   each attempt limited to `per_try_timeout`. Return the first successful result. If every
   attempt times out, raise `TimeoutError`. Only timeouts are retried: any other exception
   propagates immediately.
3. **`first_responder(fetchers)`**: `fetchers` is a list of zero-arg coroutine functions
   (think: the same query against several replicas). Start them all, return the result of
   whichever finishes first, and **cancel the losers**. Before returning, wait until the
   cancelled tasks have actually finished (otherwise their cleanup hasn't run yet).
   Hint: `asyncio.wait(..., return_when=asyncio.FIRST_COMPLETED)`.
4. **`fetch_many_with_deadline(ids, fetch, deadline)`**: `fetch(user_id)` takes an argument
   here. Fetch all ids concurrently, but stop at `deadline` seconds: return
   `{user_id: user}` for the ones that finished in time, and cancel the rest (wait for the
   cancellations to finish, as in 3). Never raise because of the deadline.

## Think about (not checked)

- In exercise 1, the fetch is cancelled when the timeout fires. Add a `try/finally`
  with a `print` inside a slow fetch to see it happen.
- If code inside `async with asyncio.timeout(...)` catches `CancelledError` and doesn't
  re-raise it, what happens to the timeout?
- For exercise 2 in production you'd add backoff between attempts. Where would
  `await asyncio.sleep(...)` go, and should it count toward the per-try timeout?
