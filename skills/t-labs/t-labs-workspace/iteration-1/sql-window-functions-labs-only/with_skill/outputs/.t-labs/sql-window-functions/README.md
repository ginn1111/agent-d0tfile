# SQL window functions: hands-on labs (SQLite)

You keep seeing `ROW_NUMBER() OVER (PARTITION BY ...)` in analytics queries. These labs take you from "what is `OVER`?" to reading and writing that pattern, plus the other window functions analytics code uses daily: running totals, moving averages, and previous/next-row comparisons.

- **Assumed prior knowledge:** basic SQL: `SELECT`, `WHERE`, `ORDER BY`, and `GROUP BY` with `SUM`/`COUNT`/`AVG`. You can run `python3` from a terminal. Everything else (including `WITH` / CTEs) is taught in the labs.
- **Runtime:** Python 3.8+ with its built-in `sqlite3` module, linked to SQLite 3.25.0 or newer (the first release with window functions). No packages to install. Tested here on Python 3.12.3 + SQLite 3.45.1.
- **Time:** roughly 30–45 minutes per lab.

## How to work through it

1. `cd labs/00-setup` and follow its README (one command: `python3 check.py`).
2. For each lab, in order: read the lab's `README.md`, edit the `qN.sql` files, run `python3 check.py` inside the lab folder until it prints `N/N passed`, then answer the questions at the bottom of the README.
3. Only after that, compare with `labs/solutions/` and check your answers in `labs/solutions/ANSWERS.md`.

Try any query on the lab data with `python3 ../_shared/run.py "SELECT ..."` (or `python3 ../_shared/run.py q1.sql`) from inside a lab folder.

## Table of contents

| # | Module | Objective: after this you can… | Sources | Mastery check |
|---|---|---|---|---|
| 00 | Setup | confirm your Python's SQLite supports window functions and run a query file against the lab data | Python `sqlite3` docs: Module constants (`sqlite_version`); SQLite 3.25.0 release log | `labs/00-setup/check.py` exits 0 |
| 01 | `OVER` and `PARTITION BY` | put an aggregate (total, count, average) next to every row, over the whole table or per group, without collapsing rows the way `GROUP BY` does | PostgreSQL tutorial §3.5; SQLite "Window Functions" §1 Introduction and §2 Aggregate Window Functions (PARTITION BY) | 3 queries pass `check.py` + questions 1–3 |
| 02 | Ranking: `ROW_NUMBER`, `RANK`, `DENSE_RANK` | number and rank rows within groups, and pick the right function for how ties should behave | PostgreSQL §9.22/9.23 "Window Functions" (general-purpose window functions table); SQLite "Built-in Window Functions" | 2 queries pass `check.py` + questions 1–3 |
| 03 | Top-N per group and deduplication | write and read the `ROW_NUMBER() OVER (PARTITION BY … ORDER BY …)` + `WHERE rn = 1` pattern to get the latest row per key or the top N per group | PostgreSQL tutorial §3.5 (filtering via sub-select; where window functions are permitted) | 2 queries pass `check.py` + questions 1–3 |
| 04 | `LAG` and `LEAD` | compare each row with the previous or next row (day-over-day change, next event per user) | PostgreSQL §9.22/9.23 (`lag`, `lead`: offset and default); SQLite "Built-in Window Functions" | 2 queries pass `check.py` + questions 1–3 |
| 05 | Running totals and window frames | build running totals and moving averages, and explain why rows with equal `ORDER BY` values ("peers") can break a running total | SQLite "Window Functions": Frame Specifications (frame type, boundaries, default frame); PostgreSQL tutorial §3.5 (default frame) | 4 queries pass `check.py` + questions 1–3 |

Each lab's README holds 3 questions plus a spare "(retry)" one; the answer key is in `labs/solutions/ANSWERS.md`.

## Advanced (not covered)

Named here so you recognise them; not taught:

- `GROUPS` frame type, the `EXCLUDE` clause, and numeric `RANGE` offsets (`RANGE BETWEEN 10 PRECEDING …`), all SQLite 3.28.0+
- The `FILTER (WHERE …)` clause on aggregate window functions
- Named windows: `WINDOW w AS (...)` and `OVER w`
- `NTILE`, `PERCENT_RANK`, `CUME_DIST`, `FIRST_VALUE`, `LAST_VALUE`, `NTH_VALUE`
- `IGNORE NULLS` / `RESPECT NULLS` (PostgreSQL has them; SQLite does not)
- Performance: indexes that match `PARTITION BY`/`ORDER BY`, and query plans
- Custom aggregate window functions (`Connection.create_window_function` in Python)
- Dialect differences (BigQuery `QUALIFY`, Snowflake/DuckDB extras)

_Updated: 2026-12-17_
