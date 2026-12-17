SELECT order_id,
       customer_id,
       amount,
       SUM(amount) OVER () AS grand_total
FROM orders
WHERE status = 'complete'
ORDER BY order_id;
