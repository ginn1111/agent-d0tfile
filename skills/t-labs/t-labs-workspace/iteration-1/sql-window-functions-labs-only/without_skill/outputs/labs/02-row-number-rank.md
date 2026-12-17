# Lab 2: Numbering rows: ROW_NUMBER, RANK, DENSE_RANK

**Goal:** read `ROW_NUMBER() OVER (PARTITION BY x ORDER BY y)` out loud and know exactly what it produces, including what happens with ties.

**Time:** about 40 minutes.

## 1. `ORDER BY` inside `OVER`

In Lab 1 the window had no order: a sum doesn't care about order. Numbering does. You give the window its own order with `ORDER BY` **inside** the parentheses:

```sql
SELECT order_id,
       order_date,
       ROW_NUMBER() OVER (ORDER BY order_date) AS rn
FROM orders
WHERE customer_id = 1
ORDER BY order_date;
```

Output:

```text
order_id | order_date | rn
---------+------------+---
101      | 2026-01-10 | 1 
103      | 2026-02-03 | 2 
107      | 2026-03-01 | 3 
115      | 2026-04-05 | 4 
123      | 2026-05-15 | 5 
(5 rows)
```

The `ORDER BY` inside `OVER` decides **how rows are numbered**. The `ORDER BY` at the end decides **how the result is printed**. They are independent; try changing the last line to `ORDER BY amount` and watch `rn` stay attached to the same orders.

## 2. Add `PARTITION BY`: numbering restarts per group

Here is the expression you keep seeing in analytics queries:

```sql
SELECT customer_id,
       order_id,
       order_date,
       ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date) AS order_seq
FROM orders
WHERE customer_id IN (1, 2)
ORDER BY customer_id, order_date;
```

Output:

```text
customer_id | order_id | order_date | order_seq
------------+----------+------------+----------
1           | 101      | 2026-01-10 | 1        
1           | 103      | 2026-02-03 | 2        
1           | 107      | 2026-03-01 | 3        
1           | 115      | 2026-04-05 | 4        
1           | 123      | 2026-05-15 | 5        
2           | 102      | 2026-01-22 | 1        
2           | 106      | 2026-02-20 | 2        
2           | 114      | 2026-04-02 | 3        
2           | 121      | 2026-05-03 | 4        
(9 rows)
```

Read it like this:

> `ROW_NUMBER()`: give each row a number 1, 2, 3, ...
> `PARTITION BY customer_id`: ...starting again at 1 for every customer...
> `ORDER BY order_date`: ...in date order.

So `order_seq = 1` is "this customer's first order", `order_seq = 3` is "their third". That's all it is.

## 3. Ties: ROW_NUMBER vs RANK vs DENSE_RANK

The three functions differ only when two rows tie on the `ORDER BY` value. South region has ties (two orders of 200, two of 180):

```sql
SELECT o.order_id,
       o.amount,
       ROW_NUMBER() OVER (ORDER BY o.amount DESC) AS row_num,
       RANK()       OVER (ORDER BY o.amount DESC) AS rnk,
       DENSE_RANK() OVER (ORDER BY o.amount DESC) AS dense_rnk
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE c.region = 'South'
ORDER BY o.amount DESC, o.order_id;
```

Output:

```text
order_id | amount | row_num | rnk | dense_rnk
---------+--------+---------+-----+----------
120      | 210.00 | 1       | 1   | 1        
104      | 200.00 | 2       | 2   | 2        
105      | 200.00 | 3       | 2   | 2        
117      | 180.00 | 4       | 4   | 3        
124      | 180.00 | 5       | 4   | 3        
109      | 150.00 | 6       | 6   | 4        
112      | 40.00  | 7       | 7   | 5        
(7 rows)
```

| Function | Ties get | After a tie | Use it when |
|---|---|---|---|
| `ROW_NUMBER()` | different numbers (which one gets the lower number is **not guaranteed**) | continues 1, 2, 3 | you need exactly one row per position, e.g. "the one latest record" |
| `RANK()` | the same number | **skips** (1, 2, 2, 4) | sports-style ranking: "joint 2nd, then 4th" |
| `DENSE_RANK()` | the same number | **no gap** (1, 2, 2, 3) | "the top 3 distinct amounts" |

**Ties and `ROW_NUMBER` are a classic bug.** If two rows tie, the database may number them either way, and the answer can change between runs or versions. Add a tiebreaker column that is unique so the order is fully determined:

```
ROW_NUMBER() OVER (ORDER BY amount DESC, order_id)   -- deterministic
```

## 4. Windows over aggregates

You can rank *groups* too. The window runs after `GROUP BY`, so it can use the aggregate:

```sql
SELECT customer_id,
       COUNT(*) AS n_orders,
       RANK() OVER (ORDER BY COUNT(*) DESC) AS busiest_rank
FROM orders
GROUP BY customer_id
ORDER BY busiest_rank, customer_id;
```

Output:

```text
customer_id | n_orders | busiest_rank
------------+----------+-------------
1           | 5        | 1           
2           | 4        | 2           
3           | 4        | 2           
4           | 3        | 4           
5           | 3        | 4           
6           | 3        | 4           
7           | 3        | 4           
(7 rows)
```

## Exercises

Write your answers in `exercises/lab02/`, then run `python3 check.py 2`.

1. **Order sequence per customer.** For every order (any status), show `customer_id`, `order_id`, `order_date`, and `order_seq`: 1 for the customer's first order by date, 2 for their second, and so on. Order by `customer_id`, `order_seq`.
2. **Rank within region.** For each *complete* order, show `region`, `order_id`, `amount`, `rnk` (`RANK()` by amount, highest first, restarting per region) and `dense_rnk` (`DENSE_RANK()`, same window). Order by `region`, `rnk`, `order_id`.
3. **Rank customers by spend.** Using *complete* orders only, show `customer_id`, `total_spent` (sum of amount), and `spend_rank` (`RANK()`, biggest spender = 1). Only customers who have complete orders appear. Order by `spend_rank`, `customer_id`.

## Check yourself

- Write down, without running it, the `order_seq` values for customer 5's orders.
- Three rows tie for 1st place. What do `RANK()` and `DENSE_RANK()` give the next row?
- Why is `ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date)` risky if a customer can place two orders on the same date? How would you fix it?
