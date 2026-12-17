-- Lab 3, Exercise 2: each customer's first order (any status, tiebreak on order_id)
-- Columns: customer_id, name, order_id, order_date, amount
-- Order by: customer_id
-- TODO: write your query below, then delete this line
SELECT o.customer_id, c.name, o.order_id, o.order_date, o.amount
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id;
