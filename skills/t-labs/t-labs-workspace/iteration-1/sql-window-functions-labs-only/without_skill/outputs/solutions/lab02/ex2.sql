SELECT c.region,
       o.order_id,
       o.amount,
       RANK()       OVER (PARTITION BY c.region ORDER BY o.amount DESC) AS rnk,
       DENSE_RANK() OVER (PARTITION BY c.region ORDER BY o.amount DESC) AS dense_rnk
FROM orders AS o
JOIN customers AS c ON c.customer_id = o.customer_id
WHERE o.status = 'complete'
ORDER BY c.region, rnk, o.order_id;
