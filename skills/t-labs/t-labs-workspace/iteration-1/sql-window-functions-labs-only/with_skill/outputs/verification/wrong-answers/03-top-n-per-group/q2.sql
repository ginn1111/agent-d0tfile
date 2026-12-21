WITH ranked AS (
  SELECT region,
         sale_id,
         amount,
         ROW_NUMBER() OVER (PARTITION BY region ORDER BY amount DESC, sale_id) AS rn
  FROM sales
)
SELECT region, sale_id, amount
FROM ranked
WHERE rn <= 2
ORDER BY region, rn;
