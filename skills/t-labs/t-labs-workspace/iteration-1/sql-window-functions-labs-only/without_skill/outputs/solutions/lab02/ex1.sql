SELECT customer_id,
       order_id,
       order_date,
       ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS order_seq
FROM orders
ORDER BY customer_id, order_seq;
