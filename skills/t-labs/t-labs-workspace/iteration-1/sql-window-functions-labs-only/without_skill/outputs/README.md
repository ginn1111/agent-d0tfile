# SQL Window Functions: hands-on labs (SQLite)

Six short labs that take you from "what does `OVER` even mean" to reading and writing the `ROW_NUMBER() OVER (PARTITION BY ...)` queries you see in analytics code. Everything runs on Python's built-in `sqlite3`; there's nothing to install.

**Total time:** about 4 to 5 hours. Labs 1 to 3 (about 2 hours) are the core; after Lab 3 you'll be able to read most of those `ROW_NUMBER` queries.

## Requirements

- Python 3.8+ (`python3 --version`)
- SQLite 3.25+ inside Python, which is where window functions arrived. Check with:
  `python3 -c "import sqlite3; print(sqlite3.sqlite_version)"`
  (Any Python from the last several years is fine.)

## Getting started

```bash
cd <this folder>
python3 setup_db.py                                  # optional: writes shop.db for a GUI or the sqlite3 CLI
python3 run_sql.py "SELECT * FROM orders LIMIT 5"    # run any query against the sample data
```

Then open `labs/01-what-is-a-window.md` and follow along.

## How each lab works

1. **Read** the lab in `labs/`. Every example query has its real output printed under it, but run them yourself with `run_sql.py` and change things: that's where it sticks.
2. **Solve** the exercises in `exercises/labNN/exN.sql`. Each file says which columns and which `ORDER BY` the answer needs, and contains a starter query. Delete the `-- TODO` line once you've written your answer.
3. **Check** your answers:

   ```bash
   python3 check.py        # everything
   python3 check.py 2      # just lab 2
   python3 check.py 2 3    # lab 2, exercise 3
   ```

   It runs your query on a fresh copy of the data and compares rows, order and column count with the reference answer (column names don't matter, numbers are compared to 2 decimals). When something is wrong it tells you how: wrong row count, wrong order, or the first row that differs.
4. **Stuck?** `python3 check.py 2 3 --show` prints the expected result table. The reference queries are in `solutions/`; try for a while before opening them, since there's often more than one correct way to write it.

Each lab ends with a few "Check yourself" questions. If you can answer them without looking, move on.

## The labs

| # | Lab | You'll learn |
|---|---|---|
| 1 | [What a window function is](labs/01-what-is-a-window.md) | `OVER ()`, `PARTITION BY`, how windows differ from `GROUP BY`, when they run |
| 2 | [ROW_NUMBER, RANK, DENSE_RANK](labs/02-row-number-rank.md) | `ORDER BY` inside `OVER`, ties, deterministic numbering, ranking groups |
| 3 | [The `WHERE rn = 1` pattern](labs/03-the-row-number-pattern.md) | dedup / latest record per key, first event per user, top-N per group |
| 4 | [LAG and LEAD](labs/04-lag-lead.md) | previous/next row, days between events, month-over-month change |
| 5 | [Running totals and frames](labs/05-running-totals-and-frames.md) | cumulative sums, moving averages, `ROWS` vs `RANGE`, the ties trap |
| 6 | [More tools and a capstone](labs/06-more-tools-and-capstone.md) | `NTILE`, `FIRST_VALUE`/`LAST_VALUE`, named `WINDOW`s, decoding a real-world query |

## The sample data

A tiny online shop (`setup_db.py` has every row, so you can check results by eye):

| Table | Rows | What's in it |
|---|---|---|
| `customers` | 8 | `customer_id`, `name`, `region` (North/South/East/West), `signup_date`. Hana (8) has never ordered. |
| `orders` | 25 | `order_id`, `customer_id`, `order_date`, `amount`, `status` (`complete` or `refunded`). Includes deliberate ties in amounts and one shared date, so you can see how the functions handle them. |
| `customer_snapshots` | 11 | An ETL-style history table: several rows per customer as their email/plan changed, plus one exact duplicate load. The newest row per customer is the current state. |

Your queries always run against a fresh in-memory copy, so you can't break anything.

## Cheat sheet

```
<function>() OVER (
    PARTITION BY <columns>     -- split rows into groups; the function restarts per group (optional)
    ORDER BY <columns>         -- order inside each group (needed for ranking, LAG/LEAD, running totals)
    ROWS BETWEEN <start> AND <end>   -- frame: which rows an aggregate adds up (optional)
)
```

- Ranking: `ROW_NUMBER()`, `RANK()`, `DENSE_RANK()`, `NTILE(n)`
- Neighbours: `LAG(x, n, default)`, `LEAD(x, n, default)`
- Values from the frame: `FIRST_VALUE(x)`, `LAST_VALUE(x)`, `NTH_VALUE(x, n)`
- Any aggregate: `SUM`, `AVG`, `COUNT`, `MIN`, `MAX`
- Windows run after `WHERE`/`GROUP BY`/`HAVING` and before the final `ORDER BY`/`LIMIT`, so to filter on one, wrap the query in a CTE and filter outside.

## Files

```
README.md          this file
labs/              the six lab guides (read these)
exercises/         your answer files (edit these)
solutions/         reference answers (spoilers)
check.py           checks your answers
run_sql.py         runs a query or .sql file and prints a table
setup_db.py        the sample data; run it to create shop.db
```

Official reference if you want more depth: the SQLite window function docs at https://www.sqlite.org/windowfunctions.html. Everything in these labs is standard SQL, so it carries over to Postgres, BigQuery, Snowflake and the rest (those also have `QUALIFY`, mentioned in Lab 3).
