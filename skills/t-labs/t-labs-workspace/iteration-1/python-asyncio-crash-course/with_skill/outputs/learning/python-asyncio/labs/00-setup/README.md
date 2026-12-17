# Lab 00: Setup

**Objective.** After this lab you can run every lab in this course and know your Python is new enough.

**Purpose.** Everything here uses only the standard library (`asyncio` ships with Python), so there is nothing to `pip install` and no virtual environment to create. The one requirement is Python 3.11 or newer, because Lab 04 uses `asyncio.timeout()`, which was added in 3.11 ([asyncio docs: Timeouts](https://docs.python.org/3/library/asyncio-task.html#timeouts)).

## The labs at a glance

| Lab | One line |
|---|---|
| 00-setup | Check your Python version and run a smoke test. |
| 01-coroutines | Write `async def` functions, `await` them, and start them from sync code with `asyncio.run()`. |
| 02-tasks | Run two things at once with `asyncio.create_task()`, and keep background tasks alive. |
| 03-gather | Fan out over many calls with `asyncio.gather()`: ordered results, partial failures. |
| 04-timeouts | Put a deadline on a call with `asyncio.timeout()`, and clean up correctly when cancelled. |
| 05-blocking | Keep sync (Flask-era) libraries from freezing the event loop with `asyncio.to_thread()`. |

## Runtime and dependencies

| Name | Version | Why the labs need it | Status |
|---|---|---|---|
| Python (CPython) | 3.11+ | `asyncio.timeout()` (3.11), `asyncio.to_thread()` (3.9) | documented minimum |
| Python (CPython) | 3.12.3 | the version these labs were built and verified on | tested |
| Third-party packages | none | — | — |

FastAPI is **not** needed. The labs teach the asyncio that FastAPI runs on; Lab 05 maps it back to FastAPI endpoints.

## Steps

1. Open a terminal and go to this folder:
   ```bash
   cd labs/00-setup
   ```
2. Check which Python `python3` is:
   ```bash
   python3 --version
   ```
   If it prints 3.10 or older, install a newer one (for example `sudo apt install python3.12`, `brew install python@3.12`, or `uv python install 3.12`) and use that command (`python3.12`) everywhere this course says `python3`.
3. Run the health check:
   ```bash
   python3 check.py
   ```
   It should end with `All good.` and exit 0. If something fails, it prints a "How to fix" line for each problem.

Optional: if your editor wants a project interpreter, point it at the same `python3` you used above. A `.venv` is fine but not required, since nothing gets installed.

Labs 01+ assume this check passed.

_Updated: 2026-12-17_
