-- Lab 3, Exercise 3: top 2 complete orders by amount per region, keeping ties
-- Columns: region, order_id, amount, rnk
-- Order by: region, rnk, order_id
-- TODO: write your query below, then delete this line
SELECT c.region, o.order_id, o.amount
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE o.status = 'complete';
