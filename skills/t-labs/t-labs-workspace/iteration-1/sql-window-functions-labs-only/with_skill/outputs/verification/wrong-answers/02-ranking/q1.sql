SELECT sale_id,
       amount,
       ROW_NUMBER() OVER (ORDER BY amount DESC, sale_id) AS rn
FROM sales
ORDER BY rn;
