SELECT order_id,
       customer_id,
       amount,
       COUNT(*) OVER (PARTITION BY customer_id) AS cust_orders,
       ROUND(100.0 * amount / SUM(amount) OVER (PARTITION BY customer_id), 1) AS pct_of_customer
FROM orders
ORDER BY customer_id, order_id;
