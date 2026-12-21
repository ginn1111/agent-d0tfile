SELECT sale_id,
       region,
       amount,
       RANK()       OVER (PARTITION BY region ORDER BY amount DESC)          AS rnk,
       DENSE_RANK() OVER (PARTITION BY region ORDER BY amount DESC)          AS dense_rnk,
       ROW_NUMBER() OVER (PARTITION BY region ORDER BY amount DESC, sale_id) AS rn
FROM sales
ORDER BY region, rn;
