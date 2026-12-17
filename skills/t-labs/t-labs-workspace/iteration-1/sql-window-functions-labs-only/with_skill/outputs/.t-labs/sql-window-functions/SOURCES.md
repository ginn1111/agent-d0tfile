# Sources

**How they were collected:** `context7` tools were not available in this session, so sources were collected with WebSearch + WebFetch. WebFetch could read the Python docs page, but the network proxy refused direct fetches of sqlite.org and postgresql.org. For those, the facts below come from WebSearch result excerpts of the official pages (search restricted to `sqlite.org` / `postgresql.org`). Every behaviour the labs rely on (default frames, peers, tie handling in ranks, `LAG`/`LEAD` NULLs, no window functions in `WHERE`) was also confirmed by running the queries on the local SQLite 3.45.1. The expected results in each `check.py` were produced that way.

| Source | URL | Used for | Collected with |
|---|---|---|---|
| SQLite: Window Functions (official) | https://sqlite.org/windowfunctions.html | Labs 01–05: what a window function is, aggregate vs built-in window functions, PARTITION BY, frame specifications, peers ("rows with the same values for all ORDER BY expressions"), the default frame `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`, the version history (EXCLUDE/GROUPS/RANGE offsets in 3.28.0) behind the "Advanced" list | WebSearch excerpts (fetch refused by proxy) |
| SQLite Release 3.25.0 (2018-09-15) | https://www3.sqlite.org/releaselog/3_25_0.html | Lab 00: minimum SQLite version 3.25.0 for window functions | WebSearch excerpt |
| PostgreSQL tutorial §3.5 Window Functions | https://www.postgresql.org/docs/current/tutorial-window.html | Labs 01, 03, 05: window function vs GROUP BY, the rule "permitted only in the SELECT list and the ORDER BY clause" (they run after WHERE/GROUP BY/HAVING), the sub-select pattern for top-N per group. SQLite says it uses the PostgreSQL docs as its reference for window-function behaviour | WebSearch excerpts (fetch refused by proxy) |
| PostgreSQL §9.23 Window Functions (function reference) | https://www.postgresql.org/docs/current/functions-window.html | Labs 02, 04: `row_number`, `rank` ("with gaps"), `dense_rank` ("without gaps"), `lag`/`lead` (offset defaults to 1, default value NULL) | WebSearch excerpts |
| Python `sqlite3` module docs | https://docs.python.org/3/library/sqlite3.html | Lab 00 and the shared helpers: `sqlite3.sqlite_version` / `sqlite_version_info` (the runtime SQLite library version), `connect()`, `Cursor.execute`/`fetchall`, `executescript` | WebFetch |

Extras (not official, not used as a basis): the W3Schools SQLite window functions page, which showed up in search and agrees with the official docs.

_Updated: 2026-12-17_
