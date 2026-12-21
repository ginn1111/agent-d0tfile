# Lab 00 solution: verification commands and real output

Run from `labs/00-setup`. Each output below was copied from a real run on the machine that built these labs (Linux, Python 3.12.3, SQLite 3.45.1), not written by hand. Your versions may differ; what matters is Python ≥ 3.8, SQLite ≥ 3.25.0, and `check.py` exiting 0.

## Python version

```bash
python3 --version
```

```text
Python 3.12.3
```
Exit code: 0

## SQLite library version (needs ≥ 3.25.0)

```bash
python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
```

```text
3.45.1
```
Exit code: 0

## End-to-end smoke test: a real window query on the lab data

```bash
python3 ../_shared/run.py "SELECT sale_id, amount, ROW_NUMBER() OVER (ORDER BY amount DESC, sale_id) AS rn FROM sales ORDER BY rn LIMIT 3"
```

```text
   sale_id | amount | rn
   --------+--------+---
   12      | 400    | 1 
   8       | 350    | 2 
   3       | 300    | 3
```
Exit code: 0

## Health check (after following the Lab 00 README)

```bash
python3 check.py
```

```text
[PASS] Python >= 3.8: found 3.12.3
[PASS] sqlite3 module importable: ok
[PASS] SQLite library >= 3.25.0 (window functions): found 3.45.1
[PASS] shared dataset loads: row counts {'sales': 14, 'daily_revenue': 10, 'customer_updates': 8}
[PASS] smoke test: ROW_NUMBER() OVER (...) runs: top sale = (12, 1)

Ready for Lab 01.
```
Exit code: 0

## Health check failing: simulated SQLite 3.22.0 (too old for window functions)

```bash
python3 -c "import sqlite3,runpy; sqlite3.sqlite_version='3.22.0'; sqlite3.sqlite_version_info=(3,22,0); runpy.run_path('check.py', run_name='__main__')"
```

```text
[PASS] Python >= 3.8: found 3.12.3
[PASS] sqlite3 module importable: ok
[FAIL] SQLite library >= 3.25.0 (window functions): found 3.22.0
       fix: Python is linked against an SQLite older than 3.25.0, which has no window functions. Use a newer Python (any python.org build of 3.8+ bundles a recent SQLite on Windows/macOS), or upgrade the system libsqlite3 (e.g. `sudo apt install libsqlite3-0`) and re-run.

1 check(s) failed. Apply the fix(es) above and re-run.
```
Exit code: 1

## Health check failing: simulated Python without the sqlite3 module

```bash
python3 -c "import sys,runpy; sys.modules['sqlite3']=None; runpy.run_path('check.py', run_name='__main__')"
```

```text
[PASS] Python >= 3.8: found 3.12.3
[FAIL] sqlite3 module importable: import failed: import of sqlite3 halted; None in sys.modules
       fix: Your Python was built without SQLite. Install a Python that includes it: the python.org installers do; on Debian/Ubuntu `sudo apt install python3` (system Python) or, when building Python yourself, install libsqlite3-dev first and rebuild.

1 check(s) failed. Apply the fix(es) above and re-run.
```
Exit code: 1

The last two runs show what a learner sees when a requirement is missing: the failing line plus a `fix:` line, and a non-zero exit code. Nothing needs installing for these labs, so there is no separate "starter" failure state.

_Updated: 2026-12-17_
