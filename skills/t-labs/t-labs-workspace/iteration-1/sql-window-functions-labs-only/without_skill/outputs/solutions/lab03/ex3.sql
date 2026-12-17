WITH ranked AS (
    SELECT c.region, o.order_id, o.amount,
           RANK() OVER (PARTITION BY c.region ORDER BY o.amount DESC) AS rnk
    FROM orders AS o
    JOIN customers AS c ON c.customer_id = o.customer_id
    WHERE o.status = 'complete'
)
SELECT region, order_id, amount, rnk
FROM ranked
WHERE rnk <= 2
ORDER BY region, rnk, order_id;
