SELECT order_id,
       order_date,
       amount,
       SUM(amount) OVER (ORDER BY order_date, order_id
                         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_revenue
FROM orders
WHERE status = 'complete'
ORDER BY order_date, order_id;
