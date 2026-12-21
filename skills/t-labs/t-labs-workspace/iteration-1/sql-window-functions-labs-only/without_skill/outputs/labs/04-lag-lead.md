# Lab 4: Looking at the previous and next row: LAG and LEAD

**Goal:** compare a row with its neighbour: time since the last order, month-over-month change.

**Time:** about 40 minutes.

## 1. LAG reads the row before, LEAD the row after

```sql
SELECT order_id,
       order_date,
       amount,
       LAG(amount)  OVER (ORDER BY order_date) AS prev_amount,
       LEAD(amount) OVER (ORDER BY order_date) AS next_amount
FROM orders
WHERE customer_id = 1
ORDER BY order_date;
```

Output:

```text
order_id | order_date | amount | prev_amount | next_amount
---------+------------+--------+-------------+------------
101      | 2026-01-10 | 120.00 | NULL        | 45.50      
103      | 2026-02-03 | 45.50  | 120.00      | 300.00     
107      | 2026-03-01 | 300.00 | 45.50       | 75.00      
115      | 2026-04-05 | 75.00  | 300.00      | 90.00      
123      | 2026-05-15 | 90.00  | 75.00       | NULL       
(5 rows)
```

"Before" and "after" mean "in the window's `ORDER BY`", so `LAG`/`LEAD` without an `ORDER BY` are meaningless. The first row has no previous row, so `LAG` gives `NULL`; the last row has no next row.

Full signature: `LAG(expr, offset, default)`. `offset` (default 1) is how many rows back; `default` replaces the `NULL` when there is no such row. `LAG(amount, 2, 0)` = the amount two rows back, or 0.

## 2. Partition so you don't compare across customers

Without `PARTITION BY`, the "previous order" of Bob's first order would be some other customer's order. Partition by customer:

```sql
SELECT customer_id,
       order_id,
       order_date,
       LAG(order_date) OVER (PARTITION BY customer_id ORDER BY order_date) AS prev_order_date
FROM orders
WHERE customer_id IN (1, 2)
ORDER BY customer_id, order_date;
```

Output:

```text
customer_id | order_id | order_date | prev_order_date
------------+----------+------------+----------------
1           | 101      | 2026-01-10 | NULL           
1           | 103      | 2026-02-03 | 2026-01-10     
1           | 107      | 2026-03-01 | 2026-02-03     
1           | 115      | 2026-04-05 | 2026-03-01     
1           | 123      | 2026-05-15 | 2026-04-05     
2           | 102      | 2026-01-22 | NULL           
2           | 106      | 2026-02-20 | 2026-01-22     
2           | 114      | 2026-04-02 | 2026-02-20     
2           | 121      | 2026-05-03 | 2026-04-02     
(9 rows)
```

## 3. Date arithmetic in SQLite

SQLite stores these dates as text. To get a number of days between two dates, convert with `julianday()`:

```sql
SELECT julianday('2026-02-03') - julianday('2026-01-10') AS days;
```

Output:

```text
days 
-----
24.00
(1 row)
```

Wrap it in `CAST(... AS INTEGER)` to get a whole number. (In Postgres you'd just subtract dates; other databases have `DATEDIFF`.)

## 4. LAG over an aggregate: month-over-month

Same trick as Lab 2: the window runs after `GROUP BY`, so it can look at the previous *group*:

```sql
SELECT strftime('%Y-%m', order_date) AS month,
       COUNT(*) AS n_orders,
       LAG(COUNT(*)) OVER (ORDER BY strftime('%Y-%m', order_date)) AS prev_n_orders
FROM orders
GROUP BY month
ORDER BY month;
```

Output:

```text
month   | n_orders | prev_n_orders
--------+----------+--------------
2026-01 | 2        | NULL         
2026-02 | 4        | 2            
2026-03 | 7        | 4            
2026-04 | 6        | 7            
2026-05 | 6        | 6            
(5 rows)
```

## Exercises

Write your answers in `exercises/lab04/`, then run `python3 check.py 4`.

1. **Days between orders.** Using *complete* orders only, for each order show `customer_id`, `order_id`, `order_date`, `prev_order_date` (the same customer's previous complete order, `NULL` for their first) and `days_since_prev` (whole days, `NULL` for their first). Order by `customer_id`, `order_date`.
2. **Month-over-month revenue.** Using *complete* orders, one row per month: `month` (`'YYYY-MM'`), `revenue` (sum of amount), `prev_revenue`, `change` (`revenue - prev_revenue`) and `pct_change` (`100.0 * change / prev_revenue`, rounded to 1 decimal). The first month has `NULL`s. Order by `month`.
3. **Orders bigger than the last one.** Using *complete* orders, return only the orders whose `amount` is greater than the same customer's previous complete order: `customer_id`, `order_id`, `prev_amount`, `amount`. Order by `customer_id`, `order_id`. *(You'll need the Lab 3 trick, because you're filtering on a window result.)*

## Check yourself

- What does `LEAD(order_date) OVER (PARTITION BY customer_id ORDER BY order_date)` return on a customer's latest order?
- Rewrite `LAG(amount)` so the first row gets `0` instead of `NULL`.
- In Exercise 1, why does it matter that refunded orders were filtered out in `WHERE` rather than after the window?
