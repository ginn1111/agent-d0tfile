# Lab 6: NTILE, FIRST_VALUE / LAST_VALUE, named windows, and a capstone

**Goal:** pick up the remaining everyday window functions, then read and write a realistic analytics query.

**Time:** about 60 minutes.

## 1. NTILE: split rows into N buckets

`NTILE(4) OVER (ORDER BY x DESC)` deals rows into 4 roughly equal buckets (quartiles), top values in bucket 1. If rows don't divide evenly, the earlier buckets get one extra row.

```sql
SELECT order_id,
       amount,
       NTILE(3) OVER (ORDER BY amount DESC, order_id) AS third
FROM orders
WHERE order_id <= 108
ORDER BY third, amount DESC;
```

Output:

```text
order_id | amount | third
---------+--------+------
107      | 300.00 | 1    
104      | 200.00 | 1    
105      | 200.00 | 1    
101      | 120.00 | 2    
102      | 80.00  | 2    
106      | 80.00  | 2    
108      | 60.00  | 3    
103      | 45.50  | 3    
(8 rows)
```

## 2. FIRST_VALUE and LAST_VALUE, and the frame trap again

`FIRST_VALUE(x)` is the value of `x` on the first row of the **frame**; `LAST_VALUE(x)` the last row of the **frame**. Remember Lab 5: with an `ORDER BY`, the default frame ends at the *current row*, so `LAST_VALUE` just returns the current row's value. That surprises everyone once:

```sql
SELECT order_id,
       amount,
       FIRST_VALUE(amount) OVER (ORDER BY order_date) AS first_amt,
       LAST_VALUE(amount)  OVER (ORDER BY order_date) AS last_amt_wrong,
       LAST_VALUE(amount)  OVER (ORDER BY order_date
                                 ROWS BETWEEN UNBOUNDED PRECEDING
                                          AND UNBOUNDED FOLLOWING) AS last_amt_right
FROM orders
WHERE customer_id = 1
ORDER BY order_date;
```

Output:

```text
order_id | amount | first_amt | last_amt_wrong | last_amt_right
---------+--------+-----------+----------------+---------------
101      | 120.00 | 120.00    | 120.00         | 90.00         
103      | 45.50  | 120.00    | 45.50          | 90.00         
107      | 300.00 | 120.00    | 300.00         | 90.00         
115      | 75.00  | 120.00    | 75.00          | 90.00         
123      | 90.00  | 120.00    | 90.00          | 90.00         
(5 rows)
```

Fix it by widening the frame to `UNBOUNDED FOLLOWING` (as above), or flip the order and use `FIRST_VALUE(...) OVER (ORDER BY order_date DESC)`.

## 3. Name a window once with WINDOW

When several columns use the same window, name it after `WHERE`/`GROUP BY`/`HAVING` and before `ORDER BY`:

```sql
SELECT order_id,
       amount,
       ROW_NUMBER() OVER w AS seq,
       SUM(amount)  OVER w AS running_total,
       AVG(amount)  OVER (w ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS avg_last_2
FROM orders
WHERE customer_id = 3
WINDOW w AS (PARTITION BY customer_id ORDER BY order_date)
ORDER BY order_date;
```

Output:

```text
order_id | amount | seq | running_total | avg_last_2
---------+--------+-----+---------------+-----------
104      | 200.00 | 1   | 200.00        | 200.00    
109      | 150.00 | 2   | 350.00        | 175.00    
117      | 180.00 | 3   | 530.00        | 165.00    
124      | 180.00 | 4   | 710.00        | 180.00    
(4 rows)
```

`OVER (w ROWS ...)` reuses the partition and order from `w` and adds a frame.

## 4. Reading a real analytics query

Here's the kind of query you described seeing. Before running it, read it using the two questions from Lab 3 and predict what it returns:

```sql
WITH latest_customer AS (
    SELECT customer_id, plan,
           ROW_NUMBER() OVER (PARTITION BY customer_id
                              ORDER BY loaded_at DESC, snapshot_id DESC) AS rn
    FROM customer_snapshots
),
customer_orders AS (
    SELECT o.customer_id,
           o.order_id,
           o.amount,
           ROW_NUMBER() OVER (PARTITION BY o.customer_id ORDER BY o.order_date, o.order_id) AS order_seq,
           SUM(o.amount) OVER (PARTITION BY o.customer_id) AS lifetime_value
    FROM orders AS o
    WHERE o.status = 'complete'
)
SELECT co.customer_id,
       lc.plan,
       co.amount AS first_order_amount,
       co.lifetime_value,
       RANK() OVER (PARTITION BY lc.plan ORDER BY co.lifetime_value DESC) AS rank_in_plan
FROM customer_orders AS co
JOIN latest_customer AS lc
  ON lc.customer_id = co.customer_id AND lc.rn = 1
WHERE co.order_seq = 1
ORDER BY lc.plan, rank_in_plan;
```

Output:

```text
customer_id | plan | first_order_amount | lifetime_value | rank_in_plan
------------+------+--------------------+----------------+-------------
2           | free | 80.00              | 340.00         | 1           
5           | free | 60.00              | 315.00         | 2           
3           | pro  | 200.00             | 710.00         | 1           
1           | pro  | 120.00             | 630.50         | 2           
4           | pro  | 200.00             | 450.00         | 3           
6           | team | 60.00              | 170.00         | 1           
(6 rows)
```

Decoded:

- `latest_customer` + `lc.rn = 1`: one row per customer, their current plan (the dedup pattern).
- `order_seq = 1`: keep only each customer's first complete order...
- ...but `lifetime_value` was computed **before** that filter, inside the CTE, so it's still the sum of *all* their complete orders. Filtering in an outer query doesn't change window values already computed in an inner one. This is a very common, deliberate trick.
- `RANK() OVER (PARTITION BY lc.plan ...)`: rank customers by lifetime value within each plan.
- Customer 7 has no snapshot, so the inner `JOIN` drops them.

## Exercises

Write your answers in `exercises/lab06/`, then run `python3 check.py 6`.

1. **First and latest order amount.** For each *complete* order, show `customer_id`, `order_id`, `amount`, `first_amount` (the amount of that customer's earliest complete order) and `last_amount` (the amount of their most recent complete order). Order customers' orders by `order_date`. Order the output by `customer_id`, `order_id`.
2. **Spend quartiles.** Using *complete* orders, show `customer_id`, `name`, `total_spent`, and `quartile` = `NTILE(4)` over total spend, biggest spenders in quartile 1. Order by `quartile`, `total_spent DESC`.
3. **Capstone: regional monthly report.** Using *complete* orders, one row per region per month: `region`, `month` (`'YYYY-MM'`), `revenue`, `running_revenue` (cumulative revenue within the region, by month), `best_month_rank` (`RANK()` of the month's revenue within the region, highest = 1), and `share_of_month` (the region's percentage of that month's total revenue across all regions, rounded to 1 decimal). Order by `region`, `month`.

*Hint for 3:* aggregate to region x month first (a CTE is easiest), then apply three different windows.

## Check yourself

- Why does `LAST_VALUE(x) OVER (ORDER BY y)` usually return `x` of the current row?
- In Section 4, why isn't `lifetime_value` just the first order's amount?
- Go find one `ROW_NUMBER() OVER (PARTITION BY ...)` in your team's analytics code. Say in one sentence what each output row represents.
