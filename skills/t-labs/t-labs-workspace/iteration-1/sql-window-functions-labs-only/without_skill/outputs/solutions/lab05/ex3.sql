SELECT order_id,
       order_date,
       amount,
       ROUND(AVG(amount) OVER (ORDER BY order_date, order_id
                               ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS moving_avg_3
FROM orders
WHERE status = 'complete'
ORDER BY order_date, order_id;
