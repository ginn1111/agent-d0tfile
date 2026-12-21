# Lab 00: Setup

**Objective:** after this lab you can confirm your Python's SQLite supports window functions and run a query file against the lab data.

**Purpose:** window functions arrived in SQLite 3.25.0 (2018). Python uses whatever SQLite library it was built or linked with, so a perfectly new Python can still have an old SQLite. This lab checks that once, so later labs fail only because of your SQL. Source: SQLite 3.25.0 release log; Python `sqlite3` docs, "Module constants".

## The labs at a glance

| Lab | One line |
|---|---|
| 00-setup | check Python + SQLite versions; learn the `run.py` helper |
| 01-over-and-partition | aggregates next to every row with `OVER ()` and `OVER (PARTITION BY …)` |
| 02-ranking | `ROW_NUMBER`, `RANK`, `DENSE_RANK`, and how each treats ties |
| 03-top-n-per-group | the `ROW_NUMBER() … WHERE rn = 1` pattern: latest row per key, top N per group |
| 04-lag-lead | previous/next row: day-over-day change, next event |
| 05-running-totals-frames | running totals, moving averages, window frames and "peers" |

## Runtime and dependencies

| Name | Version | Why the labs need it | Status |
|---|---|---|---|
| Python | ≥ 3.8 | runs the checks and the `run.py` helper | documented minimum; **tested on 3.12.3** |
| `sqlite3` (Python standard library) | ships with Python | talks to SQLite; nothing to `pip install` | tested |
| SQLite library (what `sqlite3` links to) | ≥ 3.25.0 | first release with window functions | documented minimum; **tested on 3.45.1** |

There are no third-party packages, so there is no `requirements.txt` and no virtual environment to create. A venv would contain exactly the same Python and SQLite as your system interpreter.

## Steps

1. Open a terminal in this folder: `cd labs/00-setup`
2. Check your versions:
   ```bash
   python3 --version
   python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
   ```
   You need Python ≥ 3.8 and SQLite ≥ 3.25.0. (On Windows the command may be `py` instead of `python3`.)
3. Run the health check: `python3 check.py`. It ends with `Ready for Lab 01.` and exits 0 when everything is fine. Each failed line prints a `fix:` line telling you what to do.
4. Try the query helper you'll use in every lab:
   ```bash
   python3 ../_shared/run.py "SELECT * FROM sales LIMIT 5"
   ```
   The lab data is three small tables: `sales` (14 rows: sale_id, sale_date, region, rep, amount), `daily_revenue` (10 days: day, revenue) and `customer_updates` (8 rows: a change log of customer email/plan). Look at all three with `SELECT *` now; each lab uses them. The full definition is in `../_shared/shop.sql`.

Every check builds a fresh in-memory database from `shop.sql`, so nothing you run can damage the data.

_Updated: 2026-12-17_
