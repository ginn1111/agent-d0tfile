The window-function labs are ready in `.t-labs/sql-window-functions/`. There are six short labs that run on Python's built-in `sqlite3`, with nothing to install. Each one has a check script you run yourself, and the answers are kept in a separate `solutions/` folder so you don't see them by accident.

**The labs**

| Lab | What you'll be able to do |
|---|---|
| 00-setup | confirm your Python's SQLite supports window functions; learn the `run.py` query helper |
| 01-over-and-partition | put totals/averages next to every row with `OVER ()` and `OVER (PARTITION BY …)`, without collapsing rows like `GROUP BY` |
| 02-ranking | `ROW_NUMBER` vs `RANK` vs `DENSE_RANK`, and what each does with ties |
| 03-top-n-per-group | **the pattern you keep seeing**: `ROW_NUMBER() OVER (PARTITION BY … ORDER BY …)` + `WHERE rn = 1`, for the latest row per key and the top N per group |
| 04-lag-lead | compare a row with the previous or next one (day-over-day change, next event) |
| 05-running-totals-frames | running totals, moving averages, and the "peers" trap that quietly breaks running totals when dates tie |

All labs use one small dataset (`sales`, `daily_revenue`, `customer_updates`). Each lab folder has a README (objective, short explanation with runnable examples, tasks, 3 questions plus a spare), the `qN.sql` files you edit, and a `check.py`. When something is wrong, the check prints the expected rows next to yours. You only need basic `SELECT`/`WHERE`/`GROUP BY`; CTEs (`WITH`) are taught in Lab 03. The top-level `README.md` has the full table of contents and a short "advanced, not covered" list. `SOURCES.md` lists the official docs the material is based on: the SQLite window functions page, the PostgreSQL window-function tutorial and reference, and the Python `sqlite3` docs.

**Runtime and dependencies**

| Name | Version | Why | Status |
|---|---|---|---|
| Python | ≥ 3.8 | runs the checks and the query helper | documented minimum; tested on 3.12.3 |
| `sqlite3` (standard library) | ships with Python | runs the queries; nothing to `pip install` | tested |
| SQLite library | ≥ 3.25.0 | first version with window functions | documented minimum; tested on 3.45.1 |

**Start here**

```bash
cd .t-labs/sql-window-functions/labs/00-setup
python3 check.py
```

Then follow that README and go through the labs in order: edit the `qN.sql` files, run `python3 check.py` in the lab folder until it says `N/N passed`, and answer the questions at the bottom of the README. Check yourself against `labs/solutions/ANSWERS.md` only after that.

**What I checked**

On this machine (Python 3.12.3, SQLite 3.45.1):

```
00-setup   check.py                              -> 5 PASS, "Ready for Lab 01.", exit 0
           simulated SQLite 3.22.0 / no sqlite3  -> FAIL + fix message, exit 1
01  solutions 3/3 exit 0 | starter 0/3 exit 1 | classic mistake (OVER () instead of PARTITION BY) 2/3 exit 1
02  solutions 2/2 exit 0 | starter 0/2 exit 1 | RANK used for DENSE_RANK                          1/2 exit 1
03  solutions 2/2 exit 0 | starter 0/2 exit 1 | ascending ORDER BY keeps oldest row               1/2 exit 1
04  solutions 2/2 exit 0 | starter 0/2 exit 1 | LEAD instead of LAG                               1/2 exit 1
05  solutions 4/4 exit 0 | starter 0/4 exit 1 | default RANGE frame with tied dates               3/4 exit 1
```

So the checks accept the reference answers and also catch the usual mistakes, not just the empty starter files.

One caveat on sources: my network blocked direct fetches of sqlite.org and postgresql.org. The facts from those pages came from search excerpts of the official docs, and I confirmed every behaviour the labs depend on by running the queries on SQLite 3.45.1.

Have a good weekend with it. If you'd like, I can tutor you through it afterwards: I'll run the checks on your folders, quiz you on the questions, and explain anything that didn't click.
