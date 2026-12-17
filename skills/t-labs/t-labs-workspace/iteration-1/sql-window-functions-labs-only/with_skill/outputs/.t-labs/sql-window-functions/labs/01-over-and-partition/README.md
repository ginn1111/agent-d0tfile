# Lab 01: `OVER` and `PARTITION BY`

**Objective:** after this lab you can put an aggregate (total, count, average) next to every row, over the whole table or per group, without collapsing rows the way `GROUP BY` does.

**Purpose:** "share of total", "difference from the team average" and "how many orders did this customer place" all need a row's own value *and* a group's aggregate side by side. `GROUP BY` can't give you both: it squashes each group into one row. A window function computes the aggregate over a set of rows related to the current row and keeps every row. Sources: PostgreSQL tutorial §3.5 "Window Functions"; SQLite "Window Functions", Introduction and Aggregate Window Functions.

## Concept

Any aggregate (`SUM`, `COUNT`, `AVG`, `MIN`, `MAX`) becomes a window function when you add `OVER (...)` after it.

```sql
-- GROUP BY: one row per rep
SELECT rep, MAX(amount) AS best FROM sales GROUP BY rep;

-- window: all 14 rows stay, each one shows the biggest sale in the table
SELECT sale_id, rep, amount, MAX(amount) OVER () AS biggest_overall FROM sales;
```

- `OVER ()`: empty parentheses mean "the window is every row of the result". Every row gets the same value.
- `OVER (PARTITION BY col)`: split rows into groups by `col`. Each row's window is only the rows in its own group. Think "GROUP BY, but without collapsing".

```sql
-- every sale, next to the biggest sale made by the same rep
SELECT sale_id, rep, amount,
       MAX(amount) OVER (PARTITION BY rep) AS rep_best
FROM sales
ORDER BY rep, sale_id;
```

The window sees the rows left after `FROM` and `WHERE` are applied. A `WHERE` clause therefore changes what the window aggregates.

Try both queries above with `python3 ../_shared/run.py "..."` before starting.

## Task

Edit each file, then run `python3 check.py` from this folder. Column names and the final `ORDER BY` must match exactly as stated.

1. **`q1.sql`**: every sale with the total of *all* sales. Columns: `sale_id, amount, grand_total`. `ORDER BY sale_id`.
2. **`q2.sql`**: every sale with its region's total and its region's number of sales. Columns: `sale_id, region, amount, region_total, region_sales`. `ORDER BY sale_id`.
3. **`q3.sql`**: every sale and how far its amount is above (positive) or below (negative) its region's average, rounded to 2 decimals with `ROUND(x, 2)`. Columns: `sale_id, region, amount, diff_from_region_avg`. `ORDER BY sale_id`.

Done when `check.py` prints `3/3 passed`.

## Questions

1. `SELECT region, SUM(amount) FROM sales GROUP BY region` and `SELECT region, SUM(amount) OVER (PARTITION BY region) FROM sales`: how many rows does each return, and why?
2. If you add `WHERE amount > 100` to your `q2.sql`, does `region_total` for sale 1 (North, 120) change? Why or why not?
3. What does an empty `OVER ()` mean, and when would you use it instead of `PARTITION BY`?
4. (retry) Explain the difference between `PARTITION BY` and `GROUP BY` in one sentence, then give a question about the `sales` table that needs `PARTITION BY`.

_Updated: 2026-12-17_
