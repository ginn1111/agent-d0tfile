Your window-function labs are ready. There are six short labs on SQLite through Python's built-in `sqlite3`, so there's nothing to install. Start with `README.md`, then open `labs/01-what-is-a-window.md`.

**What's in the folder**
- `labs/`: six guides, each with example queries and their real output:
  1. What a window function is (`OVER`, `PARTITION BY`, and how it differs from `GROUP BY`)
  2. `ROW_NUMBER` / `RANK` / `DENSE_RANK`, and how ties are handled
  3. **The `WHERE rn = 1` pattern.** This is where most of those `ROW_NUMBER() OVER (PARTITION BY ...)` queries come from: dedup, latest record per key, top-N per group.
  4. `LAG` / `LEAD`: days between orders, month-over-month change
  5. Running totals, moving averages, and window frames (`ROWS` vs `RANGE`)
  6. `NTILE`, `FIRST_VALUE`/`LAST_VALUE`, named windows, and a walkthrough of a realistic analytics query
- `exercises/`: 18 exercises, three per lab. Each one has a starter query and says which columns and order to return.
- `check.py`: checks your answers. `python3 check.py 3` checks lab 3. If you're stuck, `--show` prints the expected result.
- `solutions/`: reference answers. Try the exercises before opening these.
- `run_sql.py`: runs any query against the sample data, e.g. `python3 run_sql.py "SELECT * FROM orders"`.

Plan on about 4–5 hours in total. Labs 1–3 take about 2 hours and are enough to read most of the queries you've been seeing. Labs 4–6 can wait until another day.

**Verification:** every example output in the guides came from running its query. All 18 reference solutions pass the checker, and wrong answers are caught (wrong row count, wrong order, SQL errors). I tested this with Python 3.12 and SQLite 3.45. You need SQLite 3.25 or newer, which any recent Python includes.
