SELECT customer_id,
       order_id,
       amount,
       FIRST_VALUE(amount) OVER w AS first_amount,
       LAST_VALUE(amount)  OVER w AS last_amount
FROM orders
WHERE status = 'complete'
WINDOW w AS (PARTITION BY customer_id
             ORDER BY order_date, order_id
             ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)
ORDER BY customer_id, order_id;
