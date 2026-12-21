-- Lab 1, Exercise 3: compare each complete order with its region's average
-- Columns: order_id, region, amount, region_avg (2 decimals), diff_from_avg (2 decimals)
-- Order by: region, order_id
-- TODO: write your query below, then delete this line
SELECT o.order_id, c.region, o.amount
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE o.status = 'complete'
ORDER BY c.region, o.order_id;
