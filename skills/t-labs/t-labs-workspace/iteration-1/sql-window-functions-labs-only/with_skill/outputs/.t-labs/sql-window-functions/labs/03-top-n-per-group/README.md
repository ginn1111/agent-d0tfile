# Lab 03: Top-N per group and deduplication

**Objective:** after this lab you can write and read the `ROW_NUMBER() OVER (PARTITION BY … ORDER BY …)` + `WHERE rn = 1` pattern to get the latest row per key or the top N per group.

**Purpose:** this is the query you keep seeing. Analytics tables are full of change logs and duplicates ("every update to a customer is a new row"), and the standard way to get one row per key is to number rows per key and keep number 1. The same shape answers "top 3 products per category". Source: PostgreSQL tutorial §3.5 (where window functions are permitted; filtering with a sub-select).

## Concept

**You can't filter on a window function directly.** Window functions are computed after `WHERE`, `GROUP BY` and `HAVING`, so they are allowed only in the `SELECT` list and the final `ORDER BY`. This fails:

```sql
SELECT * FROM sales
WHERE ROW_NUMBER() OVER (ORDER BY amount DESC) = 1;   -- error: misuse of window function
```

**Fix: compute first, filter in an outer query.** A CTE (`WITH name AS (...)`) is a named subquery you can then select from like a table:

```sql
WITH with_avg AS (
  SELECT day, revenue,
         AVG(revenue) OVER () AS avg_revenue
  FROM daily_revenue
)
SELECT day, revenue
FROM with_avg
WHERE revenue > avg_revenue      -- filtering on a window result: OK out here
ORDER BY day;
```

A subquery in `FROM` does the same job: `SELECT … FROM (SELECT …, AVG(revenue) OVER () AS avg_revenue FROM daily_revenue) AS with_avg WHERE …`. Analytics code uses both.

**The pattern, read aloud:** `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC) AS rn … WHERE rn = 1` means "for each customer, number their rows newest first, and keep the newest one."

- `PARTITION BY` = what "per" means (per customer, per region).
- `ORDER BY` inside `OVER` = what "first" means (newest → `DESC` on the timestamp; biggest → `DESC` on the amount).
- `WHERE rn = 1` → one row per group; `WHERE rn <= N` → top N per group.

Look at `customer_updates` first: `python3 ../_shared/run.py "SELECT * FROM customer_updates"`.

## Task

Edit each file, then run `python3 check.py`.

1. **`q1.sql`**: the current state of each customer: their latest row in `customer_updates`. Columns: `customer_id, updated_at, email, plan`. `ORDER BY customer_id`.
2. **`q2.sql`**: the top 2 sales per region by `amount`; for equal amounts the lower `sale_id` wins. Columns: `region, sale_id, amount`. Order by `region`, then by rank within the region (biggest first, ties by lower `sale_id`).

Done when `check.py` prints `2/2 passed`.

## Questions

1. Why can't you write `WHERE ROW_NUMBER() OVER (...) = 1` directly in the query that computes it?
2. In `q1`, suppose a customer had two rows with the exact same `updated_at`. What would `rn = 1` return, and how would you make it deterministic?
3. If you used `RANK()` instead of `ROW_NUMBER()` to find the single top sale per region (`WHERE rnk = 1`), how many rows would North return, and why?
4. (retry) Translate into plain English: `ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY created_at ASC) AS rn` … `WHERE rn = 1`.

_Updated: 2026-12-17_
