# Lab 02: Ranking with `ROW_NUMBER`, `RANK`, `DENSE_RANK`

**Objective:** after this lab you can number and rank rows within groups, and pick the right function for how ties should behave.

**Purpose:** leaderboards, "nth purchase of each customer", "top products per category": all of them start with numbering rows in some order. The three ranking functions differ only in what happens when two rows tie, and picking the wrong one is a classic silent bug. Sources: PostgreSQL §9.23 "Window Functions" (general-purpose window functions table); SQLite "Window Functions", Built-in Window Functions.

## Concept

Ranking functions take no argument. Their meaning comes from the `ORDER BY` *inside* `OVER`:

```sql
SELECT day, revenue,
       ROW_NUMBER() OVER (ORDER BY revenue DESC) AS position
FROM daily_revenue
ORDER BY day;
```

- `ROW_NUMBER()`: 1, 2, 3, … always distinct. If two rows tie on the `ORDER BY`, which one gets the lower number is **arbitrary**. Add a tie-breaker column (`ORDER BY revenue DESC, day`) so the result is deterministic.
- `RANK()`: tied rows share a rank, and the next rank skips ("with gaps"): 1, 1, 3.
- `DENSE_RANK()`: tied rows share a rank, no skipping ("without gaps"): 1, 1, 2.

Combine with `PARTITION BY` to restart numbering in each group: `ROW_NUMBER() OVER (PARTITION BY rep ORDER BY sale_date)` numbers each rep's sales 1, 2, 3, ….

The `ORDER BY` inside `OVER` decides the numbering only. It does **not** sort your output: add a normal `ORDER BY` at the end of the query for that.

## Task

Edit each file, then run `python3 check.py`.

1. **`q1.sql`**: number all 14 sales from biggest `amount` to smallest; for equal amounts the lower `sale_id` comes first. Columns: `sale_id, amount, rn`. `ORDER BY rn`.
2. **`q2.sql`**: within each region, rank sales by `amount`, biggest first, three ways: `rnk` with `RANK()`, `dense_rnk` with `DENSE_RANK()`, and `rn` with `ROW_NUMBER()` (ties broken by lower `sale_id`). Columns: `sale_id, region, amount, rnk, dense_rnk, rn`. `ORDER BY region, rn`.

Done when `check.py` prints `2/2 passed`. Then look at North in your `q2` output: it has two sales of 300.

## Questions

1. In North, sales 3 and 6 are both 300 and sale 13 is 210. What `rnk` and `dense_rnk` do these three get, and why?
2. Why does `q1` add `sale_id` to the `ORDER BY` inside `ROW_NUMBER()`'s `OVER`? What could happen without it?
3. Does `ROW_NUMBER() OVER (ORDER BY amount DESC)` make the query's output come out sorted by amount?
4. (retry) You want "the 3 highest distinct price levels" in a product table where several products share a price. Which ranking function do you filter on, and why?

_Updated: 2026-12-17_
