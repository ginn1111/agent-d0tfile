WITH with_prev AS (
    SELECT customer_id, order_id, amount,
           LAG(amount) OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS prev_amount
    FROM orders
    WHERE status = 'complete'
)
SELECT customer_id, order_id, prev_amount, amount
FROM with_prev
WHERE amount > prev_amount          -- NULL > x is not true, so first orders drop out
ORDER BY customer_id, order_id;
