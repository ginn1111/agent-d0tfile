# Lab 05: Running totals and window frames

**Objective:** after this lab you can build running totals and moving averages, and explain why rows with equal `ORDER BY` values ("peers") can break a running total.

**Purpose:** cumulative revenue, 7-day moving averages and running balances are everywhere in dashboards. They come from one idea, the *frame*: which rows of the partition the aggregate looks at for the current row. Getting the default frame wrong produces numbers that look right on most rows and are silently wrong on others. Sources: SQLite "Window Functions", Frame Specifications; PostgreSQL tutorial §3.5.

## Concept

### 1. Adding `ORDER BY` to an aggregate window makes it cumulative

```sql
SELECT day, revenue,
       COUNT(*)     OVER (ORDER BY day) AS days_so_far,
       MAX(revenue) OVER (ORDER BY day) AS best_so_far
FROM daily_revenue ORDER BY day;
```

Without `ORDER BY`, the frame is the whole partition (lab 01). With `ORDER BY` and no explicit frame, the default frame is:

```
RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
```

which means "from the first row of the partition up to the current row **and its peers**".

### 2. Explicit frames: `ROWS BETWEEN … AND …`

```
ROWS BETWEEN <start> AND <end>
  start/end: UNBOUNDED PRECEDING | n PRECEDING | CURRENT ROW | n FOLLOWING | UNBOUNDED FOLLOWING
```

`ROWS` counts physical rows. Example: `MAX(revenue) OVER (ORDER BY day ROWS BETWEEN 1 PRECEDING AND 1 FOLLOWING)` is the biggest of yesterday, today and tomorrow. Near the edges the frame just has fewer rows.

### 3. Peers: the trap in the default frame

*Peers* are rows with equal values for every `ORDER BY` expression of the window. The default `RANGE` frame treats peers as one step: they all enter the frame together, so they all get the same running total. Try it on a table where two sales share each date:

```sql
SELECT sale_id, sale_date, COUNT(*) OVER (ORDER BY sale_date) AS n
FROM sales ORDER BY sale_date, sale_id;     -- n goes 2, 2, 4, 4, ... not 1, 2, 3, 4
```

Two fixes, either one works:
- make the window `ORDER BY` unique (add a tie-breaker such as the primary key), so there are no peers; or
- use a `ROWS` frame (`ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`), which counts rows, not peer groups.

## Task

Edit each file, then run `python3 check.py`.

1. **`q1.sql`**: running total of `daily_revenue`. Columns: `day, revenue, running_total`. `ORDER BY day`.
2. **`q2.sql`**: 3-day moving average of revenue: this day plus the 2 days before it (fewer at the start), rounded to 2 decimals. Columns: `day, revenue, moving_avg_3`. `ORDER BY day`.
3. **`q3.sql`**: running total of `sales.amount`, adding **one sale at a time** in `(sale_date, sale_id)` order. Every row must show a different total. Columns: `sale_id, sale_date, amount, running_total`. `ORDER BY sale_date, sale_id`.
4. **`q4.sql`**: the same row-by-row running total, but restarting for each region. Columns: `region, sale_id, sale_date, amount, region_running_total`. `ORDER BY region, sale_date, sale_id`.

Done when `check.py` prints `4/4 passed`.

## Questions

1. What frame does `SUM(revenue) OVER (ORDER BY day)` use when you don't write one? And `SUM(revenue) OVER ()`?
2. Why does `SUM(amount) OVER (ORDER BY sale_date)` give sales 1 and 2 the same running total (320)?
3. In `q2`, the first two days average fewer than 3 values. Why, and what would you do if the business wanted `NULL` until 3 days exist?
4. (retry) Write the `OVER (...)` clause for "the current row and the next 2 rows, in day order", and say what it returns for the last day in `daily_revenue`.

_Updated: 2026-12-17_
