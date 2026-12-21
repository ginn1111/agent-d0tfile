# Lab 04: `LAG` and `LEAD`

**Objective:** after this lab you can compare each row with the previous or next row (day-over-day change, next event per user).

**Purpose:** "change vs. yesterday", "time until the customer's next order", "did the status change since the last event?": each needs a value from a neighbouring row. Without window functions that takes a self-join; with `LAG`/`LEAD` it's one expression. Sources: PostgreSQL §9.23 "Window Functions" (`lag`, `lead`); SQLite "Window Functions", Built-in Window Functions.

## Concept

```
LAG(expr  [, offset [, default]]) OVER (ORDER BY ...)   -- value from `offset` rows BEFORE (default 1)
LEAD(expr [, offset [, default]]) OVER (ORDER BY ...)   -- value from `offset` rows AFTER  (default 1)
```

- "Before" and "after" follow the `ORDER BY` inside `OVER`. Always give one.
- When there is no such row (the first row for `LAG`, the last for `LEAD`), the result is `default`, which is `NULL` unless you pass one.
- Arithmetic with `NULL` gives `NULL`: `500 - NULL` is `NULL`.
- With `PARTITION BY`, "previous" and "next" stay inside the group, so one rep's last sale never looks at another rep's sales.

```sql
-- each sale (in sale_id order) next to the amount of the sale before it
SELECT sale_id, amount,
       LAG(amount) OVER (ORDER BY sale_id) AS prev_amount
FROM sales
ORDER BY sale_id;
```

## Task

Edit each file, then run `python3 check.py`.

1. **`q1.sql`**: for each day in `daily_revenue`: its revenue, the previous day's revenue, and the change (`revenue` minus previous). The first day has no previous day, so both are `NULL`. Columns: `day, revenue, prev_revenue, change`. `ORDER BY day`.
2. **`q2.sql`**: each sale with the date of the **same rep's** next sale (`NULL` for a rep's last sale). Order a rep's sales by `sale_date`, then `sale_id`. Columns: `rep, sale_id, sale_date, next_sale_date`. `ORDER BY rep, sale_date, sale_id`.

Done when `check.py` prints `2/2 passed`.

## Questions

1. Why is `prev_revenue` `NULL` on 2024-03-01? How would you make it show `0` instead?
2. In `q2`, what goes wrong if you leave out `PARTITION BY rep`? Name a specific row that would be wrong.
3. How would you get the revenue from 7 days earlier for each day?
4. (retry) Is `LEAD(revenue) OVER (ORDER BY day)` the same as `LAG(revenue) OVER (ORDER BY day DESC)`? Explain.

_Updated: 2026-12-17_
