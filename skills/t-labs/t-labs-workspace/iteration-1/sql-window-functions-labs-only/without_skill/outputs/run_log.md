# Run log

All commands were run from the outputs directory unless noted. "scratch copy" means a copy of the outputs folder in the session scratchpad with `solutions/*.sql` copied over `exercises/`, so the materials shipped to the user were not modified.

| # | Command | Purpose | Exit code |
|---|---|---|---|
| 1 | `python3 -c "import sqlite3,sys;print(sqlite3.sqlite_version, sys.version)"` | Check environment (SQLite 3.45.1, Python 3.12.3) | 0 |
| 2 | `python3 setup_db.py` | Build shop.db | 0 |
| 3 | `python3 run_sql.py "select count(*) from orders"` | Smoke-test runner (25 rows) | 0 |
| 4 | `python3 run_sql.py "<window fn in WHERE>"` (x2) | Capture SQLite's error text for Lab 3 | 0 (prints SQL error by design) |
| 5 | `python3 -I <scratchpad>/fill.py .` | Execute every example query in labs/*.md and embed its real output. The first run exposed an alias problem and a regex bug spanning code fences in Lab 2. Both were fixed and the script re-run. | 0 |
| 6 | `grep -n "Error" labs/*.md` | Confirm no example errors except the intentional one in Lab 3 | 0 |
| 7 | Python scan: every ```sql block has exactly one Output block, with no cross-fence matches | Integrity of the lab docs | 0 |
| 8 | `python3 check.py` (untouched skeletons) | All 18 report "not started" | 0 |
| 9 | `python3 check.py` (scratch copy, solutions as answers) | 18 passed, 0 failed | 0 |
| 10 | `python3 check.py 1 1` (scratch copy, wrong answer: no status filter) | Reports "expected 23 rows, got 25" | 1 |
| 11 | `python3 check.py 2` (scratch copy, wrong ORDER BY + bad column) | Reports "right rows, wrong order" and "SQL error: no such column" | 1 |
| 12 | `printf '...' \| python3 run_sql.py` | Interactive mode works | 0 |
| 13 | `python3 run_sql.py exercises/lab01/ex1.sql` | File mode works | 0 |
| 14 | `python3 setup_db.py` (final) | Rebuild shop.db | 0 |
| 15 | `python3 check.py` (final, skeletons) | No failures on the shipped files | 0 |
| 16 | `python3 check.py 1 1 --show` | Expected table is printed even for not-started exercises (after a fix) | 0 |
| 17 | `python3 check.py` (final scratch copy, solutions as answers) | 18 passed, 0 failed, 0 not started | 0 |
