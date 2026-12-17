SELECT customer_id,
       order_id,
       order_date,
       amount,
       SUM(amount) OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS running_total
FROM orders
WHERE status = 'complete'
ORDER BY customer_id, order_date;
