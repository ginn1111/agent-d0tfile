-- Lab 3, Exercise 1: newest snapshot per customer (tiebreak: highest snapshot_id)
-- Columns: customer_id, email, plan, loaded_at
-- Order by: customer_id
-- TODO: write your query below, then delete this line
SELECT customer_id, email, plan, loaded_at
FROM customer_snapshots;
