# Lab 1: What a window function actually is

**Goal:** understand why `SUM(amount) OVER (...)` keeps every row, while `SUM(amount) ... GROUP BY` collapses them.

**Time:** about 30 minutes.

## 1. Start with what you already know: GROUP BY

`GROUP BY` squashes many rows into one row per group:

```sql
SELECT customer_id, SUM(amount) AS total_spent, COUNT(*) AS n_orders
FROM orders
GROUP BY customer_id
ORDER BY customer_id;
```

Output:

```text
customer_id | total_spent | n_orders
------------+-------------+---------
1           | 630.50      | 5       
2           | 420.00      | 4       
3           | 710.00      | 4       
4           | 450.00      | 3       
5           | 315.00      | 3       
6           | 230.00      | 3       
7           | 440.00      | 3       
(7 rows)
```

That's useful, but the individual orders are gone. Say you want **each order and, next to it, that customer's total**. With GROUP BY alone you would compute the totals in a subquery and join them back. A window function does it in one step.

## 2. The same totals, without losing rows

```sql
SELECT order_id,
       customer_id,
       amount,
       SUM(amount) OVER (PARTITION BY customer_id) AS customer_total
FROM orders
WHERE customer_id IN (1, 2)
ORDER BY customer_id, order_id;
```

Output:

```text
order_id | customer_id | amount | customer_total
---------+-------------+--------+---------------
101      | 1           | 120.00 | 630.50        
103      | 1           | 45.50  | 630.50        
107      | 1           | 300.00 | 630.50        
115      | 1           | 75.00  | 630.50        
123      | 1           | 90.00  | 630.50        
102      | 2           | 80.00  | 420.00        
106      | 2           | 80.00  | 420.00        
114      | 2           | 130.00 | 420.00        
121      | 2           | 130.00 | 420.00        
(9 rows)
```

Read `SUM(amount) OVER (PARTITION BY customer_id)` as:

> For this row, look at **all rows with the same `customer_id`**, add up their `amount`, and write the result on this row.

Still 9 rows in, 9 rows out. That is the whole idea of a window function:

| | `GROUP BY` | window function (`OVER`) |
|---|---|---|
| Rows out | one per group | **same as rows in** |
| Can show row details next to the group value | no | **yes** |
| The "group" is called | a group | a **partition** (the *window* is the set of rows the function can see from the current row) |

## 3. `OVER ()`: the whole result is one window

Empty parentheses mean "no partitions: every row sees every row".

```sql
SELECT order_id,
       amount,
       SUM(amount) OVER ()   AS all_orders_total,
       COUNT(*)    OVER ()   AS all_orders_count
FROM orders
WHERE order_id <= 104
ORDER BY order_id;
```

Output:

```text
order_id | amount | all_orders_total | all_orders_count
---------+--------+------------------+-----------------
101      | 120.00 | 445.50           | 4               
102      | 80.00  | 445.50           | 4               
103      | 45.50  | 445.50           | 4               
104      | 200.00 | 445.50           | 4               
(4 rows)
```

Notice the total is **445.50**: the sum of only the four rows that survived `WHERE`, not the whole table. That's a key rule:

> Window functions run **after** `FROM`, `WHERE`, `GROUP BY` and `HAVING`, and **before** the final `ORDER BY` and `LIMIT`.

So the window only sees rows that `WHERE` let through. (It also means you can't put a window function inside `WHERE`; Lab 3 shows the workaround.)

## 4. Any aggregate works

`SUM`, `COUNT`, `AVG`, `MIN`, `MAX` all work with `OVER`. You can use several windows in one query, and mix them with normal arithmetic:

```sql
SELECT order_id,
       customer_id,
       amount,
       MAX(amount) OVER (PARTITION BY customer_id)                  AS biggest_for_customer,
       ROUND(100.0 * amount / SUM(amount) OVER (), 1)              AS pct_of_all_revenue
FROM orders
WHERE customer_id = 3
ORDER BY order_id;
```

Output:

```text
order_id | customer_id | amount | biggest_for_customer | pct_of_all_revenue
---------+-------------+--------+----------------------+-------------------
104      | 3           | 200.00 | 200.00               | 28.20             
109      | 3           | 150.00 | 200.00               | 21.10             
117      | 3           | 180.00 | 200.00               | 25.40             
124      | 3           | 180.00 | 200.00               | 25.40             
(4 rows)
```

Careful: despite its name, `pct_of_all_revenue` adds up to (about) 100% over just these 4 rows. `OVER ()` only sees what `WHERE` kept (customer 3's orders), the same rule as in section 3. To get a share of *all* revenue you'd compute the window first in a subquery and filter afterwards, which is exactly the trick Lab 3 teaches.

## Exercises

Write each answer in `exercises/lab01/exN.sql`, delete the `-- TODO` line, then run:

```bash
python3 check.py 1
```

Use `python3 run_sql.py exercises/lab01/ex1.sql` to see what your query returns while you work.

1. **Grand total next to each order.** For each *complete* order, show `order_id`, `customer_id`, `amount`, and the total amount of all complete orders as `grand_total`. Order by `order_id`.
2. **Share of the customer's spend.** For *every* order (any status), show `order_id`, `customer_id`, `amount`, the customer's number of orders as `cust_orders`, and the order's percentage of that customer's total spend as `pct_of_customer`, rounded to 1 decimal (`ROUND(100.0 * ..., 1)`). Order by `customer_id`, `order_id`.
3. **Compare with the region average.** Join `orders` to `customers`. For each *complete* order, show `order_id`, `region`, `amount`, the average complete-order amount in that region as `region_avg` (rounded to 2 decimals), and `amount - region_avg` as `diff_from_avg` (rounded to 2 decimals). Order by `region`, `order_id`.

*Hint for 3:* you can repeat the window expression inside the subtraction; you don't need a subquery.

## Check yourself

Before moving on, you should be able to answer these without looking:

- A query over 25 rows uses `COUNT(*) OVER (PARTITION BY region)`. How many rows come out?
- Why does `SUM(amount) OVER ()` give a different number when you add `WHERE status = 'complete'`?
