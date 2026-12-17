WITH ranked AS (
  SELECT customer_id,
         updated_at,
         email,
         plan,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_at DESC) AS rn
  FROM customer_updates
)
SELECT customer_id, updated_at, email, plan
FROM ranked
WHERE rn = 1
ORDER BY customer_id;
