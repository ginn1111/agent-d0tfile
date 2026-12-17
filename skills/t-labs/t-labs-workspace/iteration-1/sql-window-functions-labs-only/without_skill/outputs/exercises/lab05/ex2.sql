-- Lab 5, Exercise 2: company-wide running revenue, one distinct value per row
-- Columns: order_id, order_date, amount, running_revenue
-- Order by: order_date, order_id
-- TODO: write your query below, then delete this line
SELECT order_id, order_date, amount
FROM orders
WHERE status = 'complete';
