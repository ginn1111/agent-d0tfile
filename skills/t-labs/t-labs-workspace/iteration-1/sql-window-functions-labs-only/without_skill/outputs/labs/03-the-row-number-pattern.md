# Lab 3: The `WHERE rn = 1` pattern: dedup, latest record, top-N per group

**Goal:** recognise and write the query shape that most `ROW_NUMBER() OVER (PARTITION BY ...)` lines in analytics code belong to.

**Time:** about 45 minutes.

## 1. You can't filter on a window function directly

You'd like to write "give me each customer's first order" like this:

```sql
SELECT customer_id, order_id,
       ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS rn
FROM orders
WHERE rn = 1;
```

Output:

```text
Error: misuse of aliased window function rn
```

It fails because of the order of evaluation from Lab 1: `WHERE` runs **before** the window functions are computed, so `rn` doesn't exist yet. (`HAVING` has the same problem.)

## 2. The fix: compute in a CTE, filter outside

Compute the number in an inner query, then filter in the outer one:

```sql
WITH numbered AS (
    SELECT customer_id, order_id, order_date,
           ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn
    FROM orders
)
SELECT customer_id, order_id, order_date
FROM numbered
WHERE rn = 1
ORDER BY customer_id;
```

Output:

```text
customer_id | order_id | order_date
------------+----------+-----------
1           | 101      | 2026-01-10
2           | 102      | 2026-01-22
3           | 104      | 2026-02-05
4           | 105      | 2026-02-15
5           | 108      | 2026-03-02
6           | 110      | 2026-03-05
7           | 111      | 2026-03-16
(7 rows)
```

This is **the pattern**. Once you see it you'll find it everywhere:

```
WITH x AS (
    SELECT ..., ROW_NUMBER() OVER (PARTITION BY <one row per this> ORDER BY <which row wins>) AS rn
    FROM ...
)
SELECT ... FROM x WHERE rn = 1          -- or rn <= N for "top N"
```

When you meet one in your codebase, ask two questions:

1. **What's in `PARTITION BY`?** That is what the result will have *one row per* (or N rows per).
2. **What's in `ORDER BY`?** That decides *which* row wins. `DESC` on a timestamp means "the latest"; `ASC` means "the earliest".

(Some databases such as Snowflake, BigQuery and DuckDB have a `QUALIFY` clause that filters on window functions without the CTE: `... QUALIFY ROW_NUMBER() OVER (...) = 1`. SQLite doesn't, so the CTE form is what you'll write here, and it works everywhere.)

## 3. Use case: deduplicate a raw load table

`customer_snapshots` is like an ETL table that gets a new row every time something about a customer changes, and sometimes the same row is loaded twice:

```sql
SELECT * FROM customer_snapshots ORDER BY customer_id, loaded_at;
```

Output:

```text
snapshot_id | customer_id | email             | plan | loaded_at       
------------+-------------+-------------------+------+-----------------
1           | 1           | alice@old.example | free | 2026-01-05 08:00
5           | 1           | alice@new.example | pro  | 2026-03-01 08:00
2           | 2           | bob@example.com   | free | 2026-01-20 08:00
3           | 3           | chen@example.com  | free | 2026-02-02 08:00
8           | 3           | chen@example.com  | pro  | 2026-04-01 08:00
10          | 3           | chen@work.example | pro  | 2026-05-10 08:00
4           | 4           | dana@example.com  | pro  | 2026-02-14 08:00
6           | 5           | eli@example.com   | free | 2026-03-01 08:00
7           | 5           | eli@example.com   | free | 2026-03-01 08:00
9           | 6           | fay@example.com   | free | 2026-03-03 08:00
11          | 6           | fay@example.com   | team | 2026-05-12 08:00
(11 rows)
```

"The current version of each customer" = one row per `customer_id`, the newest `loaded_at` wins. Look at customer 5: two rows with the **same** `loaded_at`. Without a tiebreaker, `ROW_NUMBER` can pick either; it doesn't matter here because they're identical, but in real data the two rows might differ, and your report would change from run to run. Always end the `ORDER BY` with something unique (here `snapshot_id DESC`). That's Exercise 1.

## 4. Use case: top N per group, and why RANK sometimes beats ROW_NUMBER

"Top 2 orders per region": `PARTITION BY region ORDER BY amount DESC`, then `rn <= 2`. But if the 2nd and 3rd orders tie, `ROW_NUMBER` silently drops one of them. If ties should all be kept, use `RANK()` with `rnk <= 2`, and accept that some groups return more than 2 rows. Decide which one the business question wants; that's Exercise 3.

## Exercises

Write your answers in `exercises/lab03/`, then run `python3 check.py 3`.

1. **Current customer record.** From `customer_snapshots`, return the newest row for each customer: `customer_id`, `email`, `plan`, `loaded_at`. Break ties on `loaded_at` with the highest `snapshot_id`. Order by `customer_id`.
2. **First order per customer.** For each customer who has ordered, show `customer_id`, `name`, `order_id`, `order_date`, `amount` for their earliest order (any status; tiebreak on `order_id`). Order by `customer_id`.
3. **Top 2 per region, keeping ties.** Among *complete* orders, return the top 2 by `amount` in each region, **keeping ties** (so a region can return more than 2 rows): `region`, `order_id`, `amount`, `rnk`. Order by `region`, `rnk`, `order_id`.

## Check yourself

- In `ROW_NUMBER() OVER (PARTITION BY user_id, DATE(event_time) ORDER BY event_time DESC)`, filtered to `rn = 1`, what does each output row represent?
- Change `ORDER BY loaded_at DESC` to `ASC` in Exercise 1. What question does the query answer now?
- When is `ROW_NUMBER` the right choice for top-N, and when is `RANK`?
