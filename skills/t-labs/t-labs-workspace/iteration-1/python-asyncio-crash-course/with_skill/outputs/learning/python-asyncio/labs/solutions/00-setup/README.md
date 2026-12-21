# Lab 00 solution: verification commands and real output

Run from `labs/00-setup/`. Every output below was copied from a real run on the machine that built these labs (2026-12-17, CPython 3.12.3 on Linux). Your paths and timings may differ slightly.

## 1. Runtime version

```console
$ python3 --version
Python 3.12.3
```

## 2. The asyncio APIs the labs use (there are no third-party dependencies)

```console
$ python3 -c "import asyncio, sys; print(sys.version_info[:3], all(hasattr(asyncio, n) for n in ('timeout', 'to_thread', 'gather')))"
(3, 12, 3) True
```

## 3. End-to-end smoke test (the health check)

```console
$ python3 check.py
PASS  Python 3.12.3 (need >= 3.11)  [/usr/bin/python3]
PASS  asyncio has: run, create_task, gather, sleep, timeout, wait_for, to_thread
PASS  smoke test: gather -> [1, 2] in 0.10s (concurrent)

All good. Start with ../01-coroutines/README.md
```
Exit code: 0.

## What failure looks like

Python older than 3.11 (simulated with the check's testing hook):

```console
$ TLABS_FAKE_PYTHON_VERSION=3.10.12 python3 check.py
FAIL  Python 3.10.12 (need >= 3.11)  [/usr/bin/python3]
FAIL  asyncio is missing: timeout

How to fix:
  - Install Python 3.11 or newer (e.g. `sudo apt install python3.12`, `brew install python@3.12`, or `uv python install 3.12`) and run the labs with that interpreter, e.g. `python3.12 check.py`.
  - These arrive with Python 3.11+; upgrading Python (above) fixes this.
```
Exit code: 1.

An asyncio API missing even though Python is new enough (simulated by deleting `asyncio.timeout` before running the check; in real life this is usually a local `asyncio.py` shadowing the stdlib):

```console
$ python3 -c "import asyncio, runpy; del asyncio.timeout; runpy.run_path('check.py', run_name='__main__')"
PASS  Python 3.12.3 (need >= 3.11)  [/usr/bin/python3]
FAIL  asyncio is missing: timeout

How to fix:
  - Your Python is new enough, so something is shadowing the stdlib: asyncio was loaded from /usr/lib/python3.12/asyncio/__init__.py. Rename any local file or folder called asyncio(.py) and delete its __pycache__, then rerun.
```
Exit code: 1.

_Updated: 2026-12-17_
