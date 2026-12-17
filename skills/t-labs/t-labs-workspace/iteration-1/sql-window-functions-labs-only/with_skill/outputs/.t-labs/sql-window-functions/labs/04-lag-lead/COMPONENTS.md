# Lab 04 components

| File | What it is | Edit it? |
|---|---|---|
| `README.md` | objective, concept, task, questions | no |
| `q1.sql` | your answer to task 1: day-over-day change | yes |
| `q2.sql` | your answer to task 2: same rep's next sale date | yes |
| `check.py` | runs each `qN.sql` on a fresh copy of the data and compares with the expected rows; `python3 check.py [folder]` | no |
| `../_shared/shop.sql` | the lab dataset (`sales`, `daily_revenue`, `customer_updates`) | no |
| `../_shared/run.py` | try any query: `python3 ../_shared/run.py q1.sql` | no |
| `../_shared/db.py`, `../_shared/checklib.py` | database loader and comparison logic used by `check.py` | no |

This lab has no `fixtures/` folder: all labs share `../_shared/shop.sql`.

_Updated: 2026-12-17_
