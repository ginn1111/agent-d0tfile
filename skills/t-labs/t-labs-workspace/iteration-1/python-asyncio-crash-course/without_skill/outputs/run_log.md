# Run log: verification commands actually run

All commands run from `learning/asyncio-crash-course/` unless noted. Python 3.12.3, standard library only.

| # | Command | Exit code | Result |
|---|---------|-----------|--------|
| 1 | `python3 --version` (in outputs/) | 0 | Python 3.12.3 |
| 2 | `python3 -c "import fastapi, uvicorn"` / `import httpx` | 1 | Not installed. `fastapi_demo.py` is therefore NOT run-verified, only byte-compiled (row 15) |
| 3 | `python3 labs/lab01_coroutines/check.py --solution` | 0 | 5/5 PASS |
| 4 | `python3 labs/lab01_coroutines/check.py` (untouched exercise) | 1 | 4 TODO, 1 FAIL (bug-hunt stub fails as designed: `'coroutine' object is not subscriptable`) |
| 5 | `python3 labs/lab02_tasks/check.py --solution` | 0 | 5/5 PASS |
| 6 | `python3 labs/lab02_tasks/check.py` | 1 | 5 TODO |
| 7 | `python3 labs/lab03_gather/check.py --solution` | 0 | 6/6 PASS |
| 8 | `python3 labs/lab03_gather/check.py` (first version) | 1 | 1 PASS on the empty stub (case 2b): bug in the checker, since `NotImplementedError` subclasses `RuntimeError`. Fixed by switching the case to `ConnectionError` |
| 9 | `python3 labs/lab03_gather/check.py` / `--solution` (after fix) | 1 / 0 | 6 TODO / 6/6 PASS |
| 10 | `python3 labs/lab04_timeouts/check.py --solution` | 0 | 7/7 PASS |
| 11 | `python3 labs/lab04_timeouts/check.py` | 1 | 7 TODO |
| 12 | `python3 labs/lab05_blocking/check.py --solution` | 0 | 3/3 PASS |
| 13 | `python3 labs/lab05_blocking/check.py` | 1 | 2 TODO, 1 FAIL (bug-hunt stub fails as designed: ticker ran 0 times) |
| 14 | First mutation-test attempt | n/a (killed) | Hung on a stray `cat > /dev/null` reading stdin; stopped and rerun as row 16 |
| 15 | `python3 -m py_compile labs/lab05_blocking/fastapi_demo.py` | 0 | Syntax OK |
| 16 | Mutation tests: run each check.py against the solution with one known mistake injected (in memory, via `python3 -c`) | 1 each (expected) | Each mistake was caught: lab2 sequential awaits, cancel without await, swallowed CancelledError, no strong task refs; lab3 gather instead of TaskGroup; lab4 losers not awaited, retry catching all exceptions; lab5 no yield in CPU loop, to_thread removed. **Gap found:** lab5 "kept `time.sleep`, fixed only the legacy call" still PASSED (10 ticks vs threshold 10) |
| 17 | Raised lab5 case-2 threshold to 15 ticks, reran that mutant | 1 | Now FAILs (10 ticks) |
| 18 | `python3 labs/lab05_blocking/check.py --solution` x8 | 0 (all 8) | Stable with the new threshold |
| 19 | Extracted every complete snippet (`asyncio.run(main())`) from `concepts.md` and lab3 `README.md`, ran each with `python3 -c` | 0 (all 3) | Output matches the text (e.g. `bad: 3.0 / good: 1.0`; gather leaves orphans running) |
| 20 | All five `check.py --solution`, 5 rounds (25 runs) | 0 (all) | 0 flaky failures |
| 21 | All five `check.py` against the untouched exercises | 1 (all 5) | Nothing passes before you write code |
| 22 | `find learning -name __pycache__ -exec rm -rf {} +` | 0 | Cleaned up bytecode from test runs |

Not verified: `fastapi_demo.py` under a real uvicorn server (FastAPI isn't installed here, and this run was told not to write outside the outputs dir).
Timing-based checks have been stable on this machine; on a heavily loaded machine they could flake.
