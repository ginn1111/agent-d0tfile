# Lab 00 components

| File | What it is | Edit it? |
|---|---|---|
| `README.md` | lab overview, runtime table, setup steps | no |
| `check.py` | health check: Python version, `sqlite3` import, SQLite ≥ 3.25.0, dataset loads, one window query runs | no |
| `../_shared/shop.sql` | the lab dataset: `sales`, `daily_revenue`, `customer_updates` | no |
| `../_shared/db.py` | builds a fresh in-memory database from `shop.sql`; formats result tables | no |
| `../_shared/run.py` | run a `.sql` file or a quoted query and print the result | no |
| `../_shared/checklib.py` | comparison logic used by every lab's `check.py` | no |

_Updated: 2026-12-17_
