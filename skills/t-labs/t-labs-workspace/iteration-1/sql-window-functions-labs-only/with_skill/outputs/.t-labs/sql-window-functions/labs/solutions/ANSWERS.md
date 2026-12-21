# Answer key: conceptual questions

Check yourself only after the lab's `check.py` passes and you've written your own answers. Reference queries are in the matching `solutions/NN-*/` folder.

## Lab 01: `OVER` and `PARTITION BY`

1. `GROUP BY region` returns **3 rows** (one per region: North, South, West). The `PARTITION BY` version returns **14 rows**, one per sale, each showing its region's total. `GROUP BY` collapses each group; a window function computes over the group and keeps every row.
2. **Yes.** The window only sees rows that survive `WHERE`. North drops sale 9 (80), so North's total goes from 1010 to 930. Window functions run after `WHERE`.
3. `OVER ()` makes the window the entire result set: every row gets the same aggregate. Use it for "compared to everything" values: grand total, share of total (`amount * 1.0 / SUM(amount) OVER ()`), overall average.
4. (retry) `GROUP BY` turns each group into one output row; `PARTITION BY` computes the aggregate per group but keeps every input row. Example needing it: "show each sale with its rep's total sales", or "what fraction of its region's revenue is each sale?"

## Lab 02: Ranking

1. Sales 3 and 6: `rnk` 1, `dense_rnk` 1. Sale 13: `rnk` **3** (`RANK` skips 2 because two rows share rank 1, "with gaps"), `dense_rnk` **2** (`DENSE_RANK` never skips).
2. With ties on `amount` (3 and 6 at 300, 2 and 5 at 200, …), `ROW_NUMBER` must still give distinct numbers, and without a tie-breaker the database may order the tied rows either way. The result could change between runs or SQLite versions. Adding `sale_id` makes the numbering deterministic.
3. **No.** The `ORDER BY` inside `OVER` only decides how numbers are assigned. Output order is set only by the query's final `ORDER BY`. Without one, the order is undefined (it often *looks* sorted, which is why this trips people up).
4. (retry) `DENSE_RANK() … WHERE dr <= 3`: products sharing a price share a rank and there are no gaps, so ranks 1–3 are exactly the 3 highest distinct prices. `RANK` would skip numbers after ties and might cover fewer than 3 price levels; `ROW_NUMBER` would count products, not prices.

## Lab 03: Top-N per group

1. Window functions are evaluated after `WHERE` (and `GROUP BY`/`HAVING`), so when `WHERE` runs, the row number doesn't exist yet. They're allowed only in the `SELECT` list and the final `ORDER BY`. SQLite reports "misuse of window function". Compute in a CTE or subquery, then filter in the outer query.
2. The two rows are peers on `updated_at`, so `ROW_NUMBER` picks one of them arbitrarily: `rn = 1` might return either, and could change between runs. Add a tie-breaker that reflects "latest", e.g. `ORDER BY updated_at DESC, update_id DESC` (an ever-increasing id or ingestion timestamp).
3. **2 rows**: sales 3 and 6 both have 300, so both get `RANK()` = 1. Use `RANK` when you *want* all tied winners; use `ROW_NUMBER` with a tie-breaker when you need exactly one row per group.
4. (retry) "For each user, number their rows from oldest to newest, and keep only the oldest one": each user's first record (e.g. signup event, first order).

## Lab 04: `LAG` and `LEAD`

1. There's no row before the first day in `ORDER BY day` order, so `LAG` returns its default, which is `NULL`. `change` is then `revenue - NULL` = `NULL`. To show 0, pass a default: `LAG(revenue, 1, 0) OVER (ORDER BY day)`. (Think about whether 0 is honest for a change on the first day; `NULL` often is the right answer.)
2. Without `PARTITION BY rep`, "next" means the next sale by *anyone* in `(sale_date, sale_id)` order. Example: Ana's last sale (13, 2024-03-07) would get the date of sale 14 (Ben, 2024-03-07) instead of `NULL`; Ana's sale 1 would get sale 2's date (2024-03-01, Ben) instead of 2024-03-03.
3. `LAG(revenue, 7) OVER (ORDER BY day)`. The offset is the second argument. The first 7 days get `NULL`. This assumes one row per day with no gaps, which `daily_revenue` guarantees.
4. (retry) **Yes.** Both return the value of the row that comes next in ascending day order. Reversing the window's `ORDER BY` turns "previous" into "next". (The output order is still decided by the outer `ORDER BY`.)

## Lab 05: Running totals and frames

1. With `ORDER BY` and no frame: `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, i.e. from the start of the partition to the current row *including its peers*. Days are unique, so here that equals a row-by-row running total. With `OVER ()` (no `ORDER BY`), all rows are peers, so the frame is the whole partition: every row gets the grand total, 5110.
2. Sales 1 and 2 share `sale_date` 2024-03-01, so they're peers under `ORDER BY sale_date`. The default `RANGE` frame includes the current row's peers, so both rows' frames contain both sales: 120 + 200 = 320. Fix: a `ROWS` frame, or a unique window ordering (`ORDER BY sale_date, sale_id`).
3. The frame `ROWS BETWEEN 2 PRECEDING AND CURRENT ROW` simply has fewer rows near the start (1 on day 1, 2 on day 2), and `AVG` averages what's there. To return `NULL` until 3 days exist, count the rows in the same frame and only average when there are 3: `CASE WHEN COUNT(*) OVER (ORDER BY day ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) = 3 THEN ROUND(AVG(revenue) OVER (ORDER BY day ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) END`.
4. (retry) `OVER (ORDER BY day ROWS BETWEEN CURRENT ROW AND 2 FOLLOWING)`. On the last day (2024-03-10) the frame contains just that row, so e.g. `SUM(revenue)` returns 590.

_Updated: 2026-12-17_
