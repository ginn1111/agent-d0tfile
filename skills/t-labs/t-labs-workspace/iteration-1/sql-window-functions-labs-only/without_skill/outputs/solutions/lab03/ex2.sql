WITH numbered AS (
    SELECT o.customer_id, c.name, o.order_id, o.order_date, o.amount,
           ROW_NUMBER() OVER (
               PARTITION BY o.customer_id
               ORDER BY o.order_date, o.order_id
           ) AS rn
    FROM orders AS o
    JOIN customers AS c ON c.customer_id = o.customer_id
)
SELECT customer_id, name, order_id, order_date, amount
FROM numbered
WHERE rn = 1
ORDER BY customer_id;
