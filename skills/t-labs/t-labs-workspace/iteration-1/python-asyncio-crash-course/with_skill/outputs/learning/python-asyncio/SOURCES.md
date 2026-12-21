# Sources

Collected with WebFetch (no `context7` tools were available in this session). All three are official project documentation. Fetched 2026-12-17.

| # | Source | URL | Used for |
|---|---|---|---|
| 1 | Python docs: *Coroutines and Tasks* (asyncio-task) | https://docs.python.org/3/library/asyncio-task.html | Lab 01 (Coroutines, Awaitables: calling `async def` returns a coroutine; `asyncio.run`), Lab 02 (Creating tasks, including the weak-reference warning and the background-task set pattern), Lab 03 (Running tasks concurrently: `gather` result order, `return_exceptions`, other awaitables not cancelled on first error), Lab 04 (Timeouts: `asyncio.timeout()` added in 3.11, `TimeoutError` conversion, `wait_for`; Task cancellation: `CancelledError` is a `BaseException`, clean up with `try/finally`, don't swallow), Lab 05 (Running in threads: `asyncio.to_thread()` added in 3.9). Version minimums in Lab 00. |
| 2 | Python docs: *Developing with asyncio* (asyncio-dev) | https://docs.python.org/3/library/asyncio-dev.html | Lab 01 (Detect never-awaited coroutines: the `RuntimeWarning` and its fixes), Lab 05 (Running blocking code: blocking calls delay all tasks). Debug mode is listed under "Advanced (not covered)". |
| 3 | FastAPI docs: *Concurrency and async / await* | https://fastapi.tiangolo.com/async/ (fetched from the source file https://raw.githubusercontent.com/fastapi/fastapi/master/docs/en/docs/async.md, because the site refused the fetch) | Lab 05: `def` path operations run in an external threadpool, `async def` ones run on the event loop; "if you just don't know, use normal `def`"; you can mix both kinds. |

Attempted but not reachable from this machine: PEP 492 (https://peps.python.org/pep-0492/, proxy refused). Nothing in the course depends on it.

_Updated: 2026-12-17_
