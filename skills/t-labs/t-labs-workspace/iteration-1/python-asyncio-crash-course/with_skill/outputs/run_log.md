# Run log: verification commands actually run

Machine: Linux, CPython 3.12.3 (`/usr/bin/python3`), 2026-12-17. No third-party packages are used, so no venv was created.

## Environment probes

| Command | Exit |
|---|---|
| `python3 --version` → `Python 3.12.3` | 0 |
| `python3 -c "import asyncio, sys; print(sys.version_info[:3], all(hasattr(asyncio, n) for n in ('timeout', 'to_thread', 'gather')))"` → `(3, 12, 3) True` | 0 |

## Final verification matrix (after the last edits)

Paths are relative to `learning/python-asyncio/labs/`. "Wrong answer" = the classic mistake for each lab, written under `verification/wrong-answers/` (outside the learner's folder):
- 01: forgot `await` on the fetches
- 02: `await asyncio.create_task(...)` one at a time, and no reference kept to the background task
- 03: `as_completed` (completion order) instead of `gather`, and plain `gather` without `return_exceptions` for the safe version
- 04: `except asyncio.CancelledError` instead of `TimeoutError`, and swallowing cancellation in `guarded`
- 05: calling the sync function directly inside `async def`

| # | Command | Expected | Exit |
|---|---|---|---|
| 1 | `cd 00-setup && python3 check.py` | 0 | 0 |
| 2 | `cd 00-setup && TLABS_FAKE_PYTHON_VERSION=3.10.12 python3 check.py` (Python too old) | non-zero + fix message | 1 |
| 3 | `cd 00-setup && python3 -c "import asyncio, runpy; del asyncio.timeout; runpy.run_path('check.py', run_name='__main__')"` (API missing) | non-zero + fix message | 1 |
| 4 | `cd 01-coroutines && python3 check.py ../solutions/01-coroutines` | 0 | 0 |
| 5 | `cd 01-coroutines && python3 check.py` (starter) | non-zero | 1 |
| 6 | `cd 01-coroutines && python3 check.py ../../../../verification/wrong-answers/01-coroutines` | non-zero | 1 |
| 7 | `cd 02-tasks && python3 check.py ../solutions/02-tasks` | 0 | 0 |
| 8 | `cd 02-tasks && python3 check.py` (starter) | non-zero | 1 |
| 9 | `cd 02-tasks && python3 check.py ../../../../verification/wrong-answers/02-tasks` | non-zero | 1 |
| 10 | `cd 03-gather && python3 check.py ../solutions/03-gather` | 0 | 0 |
| 11 | `cd 03-gather && python3 check.py` (starter) | non-zero | 1 |
| 12 | `cd 03-gather && python3 check.py ../../../../verification/wrong-answers/03-gather` | non-zero | 1 |
| 13 | `cd 04-timeouts && python3 check.py ../solutions/04-timeouts` | 0 | 0 |
| 14 | `cd 04-timeouts && python3 check.py` (starter) | non-zero | 1 |
| 15 | `cd 04-timeouts && python3 check.py ../../../../verification/wrong-answers/04-timeouts` | non-zero | 1 |
| 16 | `cd 05-blocking && python3 check.py ../solutions/05-blocking` | 0 | 0 |
| 17 | `cd 05-blocking && python3 check.py` (starter) | non-zero | 1 |
| 18 | `cd 05-blocking && python3 check.py ../../../../verification/wrong-answers/05-blocking` | non-zero | 1 |

## Extra checks

| Check | Result |
|---|---|
| Timing flakiness: each solution check run 5× in a loop (25 runs) | 0 failures |
| Each starter's `__main__` demo run with the solution bodies swapped in (copies in the scratchpad) | all 5 exited 0, printed the expected values and timings (e.g. `fetch_two` 0.20s, `handle_request` 0.20s) |
| Every generated `.md` file (16) ends with `_Updated: 2026-12-17_` | all 16 pass |

## Fixes made because of verification

- Lab 05: the first heartbeat check passed the wrong answer, because the heartbeat's 0.2 s window started only after the blocking call returned. Changed it to start the heartbeat task first. Now the wrong answer gets 1 tick (fails) and the solution gets ~10.
- Lab 03: made failure messages explicit ("NOT in input order"; "the failure escaped and a/c were lost") instead of a generic exception line.
- Lab 00: the "asyncio API missing" fix message wrongly said "upgrade Python" when Python was already new enough. It now points at a shadowing `asyncio.py`.
