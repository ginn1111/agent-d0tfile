# Lab 05 components

| File | What it is | Edit it? |
|---|---|---|
| `README.md` | objective, concept, task, questions | no |
| `q1.sql` | your answer to task 1: running total of daily revenue | yes |
| `q2.sql` | your answer to task 2: 3-day moving average | yes |
| `q3.sql` | your answer to task 3: row-by-row running total with tied dates | yes |
| `q4.sql` | your answer to task 4: running total per region | yes |
| `check.py` | runs each `qN.sql` on a fresh copy of the data and compares with the expected rows; `python3 check.py [folder]` | no |
| `../_shared/shop.sql` | the lab dataset (`sales`, `daily_revenue`, `customer_updates`) | no |
| `../_shared/run.py` | try any query: `python3 ../_shared/run.py q1.sql` | no |
| `../_shared/db.py`, `../_shared/checklib.py` | database loader and comparison logic used by `check.py` | no |

This lab has no `fixtures/` folder: all labs share `../_shared/shop.sql`.

_Updated: 2026-12-17_
