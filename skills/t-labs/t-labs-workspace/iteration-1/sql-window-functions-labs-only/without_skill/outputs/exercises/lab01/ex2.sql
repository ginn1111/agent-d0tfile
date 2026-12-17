-- Lab 1, Exercise 2: share of the customer's spend (all orders, any status)
-- Columns: order_id, customer_id, amount, cust_orders, pct_of_customer (1 decimal)
-- Order by: customer_id, order_id
-- TODO: write your query below, then delete this line
SELECT order_id, customer_id, amount
FROM orders
ORDER BY customer_id, order_id;
