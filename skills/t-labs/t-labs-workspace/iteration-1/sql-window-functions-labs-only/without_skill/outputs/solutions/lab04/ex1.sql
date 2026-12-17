-- "WINDOW w AS (...)" names a window once so it can be reused (covered in Lab 6).
SELECT customer_id,
       order_id,
       order_date,
       LAG(order_date) OVER w AS prev_order_date,
       CAST(julianday(order_date) - julianday(LAG(order_date) OVER w) AS INTEGER) AS days_since_prev
FROM orders
WHERE status = 'complete'
WINDOW w AS (PARTITION BY customer_id ORDER BY order_date)
ORDER BY customer_id, order_date;
