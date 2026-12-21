# Lab 5: Running totals, moving averages, and window frames

**Goal:** build running totals and moving averages, and understand the *frame*: the part of the partition an aggregate actually adds up.

**Time:** about 50 minutes. This is the trickiest lab; take it slowly.

## 1. Add ORDER BY to an aggregate and it becomes a running total

In Lab 1, `SUM(amount) OVER (PARTITION BY customer_id)` gave every row the *same* total. Add an `ORDER BY` and the meaning changes:

```sql
SELECT order_id,
       order_date,
       amount,
       SUM(amount) OVER (PARTITION BY customer_id)                      AS customer_total,
       SUM(amount) OVER (PARTITION BY customer_id ORDER BY order_date)  AS running_total
FROM orders
WHERE customer_id = 1
ORDER BY order_date;
```

Output:

```text
order_id | order_date | amount | customer_total | running_total
---------+------------+--------+----------------+--------------
101      | 2026-01-10 | 120.00 | 630.50         | 120.00       
103      | 2026-02-03 | 45.50  | 630.50         | 165.50       
107      | 2026-03-01 | 300.00 | 630.50         | 465.50       
115      | 2026-04-05 | 75.00  | 630.50         | 540.50       
123      | 2026-05-15 | 90.00  | 630.50         | 630.50       
(5 rows)
```

Why? Because adding `ORDER BY` silently changes the **frame**.

## 2. The frame

For aggregate functions (`SUM`, `AVG`, `COUNT`, `MIN`, `MAX`, `FIRST_VALUE`, `LAST_VALUE`...) the window has three layers:

1. **Partition** (`PARTITION BY`): which rows are in the group at all.
2. **Order** (`ORDER BY`): how they're lined up.
3. **Frame**: which slice of the lined-up partition this row's aggregate uses.

The defaults are:

| You wrote | Default frame | Effect |
|---|---|---|
| no `ORDER BY` | the whole partition | every row gets the group total |
| `ORDER BY x` | `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` | running total *up to and including rows tied with the current one* |

You can write a frame explicitly:

```
ROWS BETWEEN <start> AND <end>
    start / end can be:  UNBOUNDED PRECEDING | n PRECEDING | CURRENT ROW | n FOLLOWING | UNBOUNDED FOLLOWING
```

`ROWS` counts physical rows. `RANGE` works on values of the `ORDER BY` column: rows with the same value ("peers") are always in or out together.

(Ranking functions and `LAG`/`LEAD` ignore the frame; it only matters for aggregates and `FIRST_VALUE`/`LAST_VALUE`/`NTH_VALUE`.)

## 3. The RANGE trap: ties

Orders 124 and 125 were both placed on 2026-05-20. Watch the running total when ordering by date only:

```sql
SELECT order_id,
       order_date,
       amount,
       SUM(amount) OVER (ORDER BY order_date)                     AS default_range,
       SUM(amount) OVER (ORDER BY order_date
                         ROWS BETWEEN UNBOUNDED PRECEDING
                                  AND CURRENT ROW)                 AS rows_frame,
       SUM(amount) OVER (ORDER BY order_date, order_id)           AS with_tiebreak
FROM orders
WHERE order_date >= '2026-05-01'
ORDER BY order_date, order_id;
```

Output:

```text
order_id | order_date | amount | default_range | rows_frame | with_tiebreak
---------+------------+--------+---------------+------------+--------------
120      | 2026-05-01 | 210.00 | 210.00        | 210.00     | 210.00       
121      | 2026-05-03 | 130.00 | 340.00        | 340.00     | 340.00       
122      | 2026-05-09 | 250.00 | 590.00        | 590.00     | 590.00       
123      | 2026-05-15 | 90.00  | 680.00        | 680.00     | 680.00       
124      | 2026-05-20 | 180.00 | 970.00        | 860.00     | 860.00       
125      | 2026-05-20 | 110.00 | 970.00        | 970.00     | 970.00       
(6 rows)
```

With the default `RANGE` frame, both 05-20 rows show the *same* running total, because each one includes its peer. Neither is "wrong", but if you expected a strictly increasing running total per row, you want `ROWS` and/or a unique tiebreaker in the `ORDER BY`. (With `ROWS` and no tiebreaker, which of the tied rows comes first isn't guaranteed.)

## 4. Moving windows

A frame that slides: "this row and the 2 before it" is a 3-row moving window:

```sql
SELECT order_id,
       order_date,
       amount,
       ROUND(AVG(amount) OVER (ORDER BY order_date, order_id
                               ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg_3,
       COUNT(*)          OVER (ORDER BY order_date, order_id
                               ROWS BETWEEN 2 PRECEDING AND CURRENT ROW)     AS rows_in_frame
FROM orders
WHERE order_id <= 108
ORDER BY order_date, order_id;
```

Output:

```text
order_id | order_date | amount | moving_avg_3 | rows_in_frame
---------+------------+--------+--------------+--------------
101      | 2026-01-10 | 120.00 | 120.00       | 1            
102      | 2026-01-22 | 80.00  | 100.00       | 2            
103      | 2026-02-03 | 45.50  | 81.83        | 3            
104      | 2026-02-05 | 200.00 | 108.50       | 3            
105      | 2026-02-15 | 200.00 | 148.50       | 3            
106      | 2026-02-20 | 80.00  | 160.00       | 3            
107      | 2026-03-01 | 300.00 | 193.33       | 3            
108      | 2026-03-02 | 60.00  | 146.67       | 3            
(8 rows)
```

The first two rows average fewer than 3 values (look at `rows_in_frame`). Real dashboards often hide those, or use `CASE WHEN rows_in_frame = 3 THEN ... END`.

## Exercises

Write your answers in `exercises/lab05/`, then run `python3 check.py 5`.

1. **Customer running spend.** Using *complete* orders, show `customer_id`, `order_id`, `order_date`, `amount`, and `running_total`: that customer's cumulative complete spend up to and including this order. Order by `customer_id`, `order_date`.
2. **Company running revenue, strictly per row.** Using *complete* orders, show `order_id`, `order_date`, `amount`, and `running_revenue` across all customers, ordered by `order_date` then `order_id`, so that every row has its own value even when dates tie. Order by `order_date`, `order_id`.
3. **3-order moving average.** Using *complete* orders ordered by `order_date`, `order_id`, show `order_id`, `order_date`, `amount`, and `moving_avg_3`: the average of this order and the two complete orders before it (fewer at the start), rounded to 2 decimals. Order by `order_date`, `order_id`.

## Check yourself

- Why does adding `ORDER BY` to `SUM(...) OVER (PARTITION BY ...)` change its result?
- What frame gives "the total of the whole partition" even when there's an `ORDER BY`?
- Write the frame for a centered 5-row moving average.
