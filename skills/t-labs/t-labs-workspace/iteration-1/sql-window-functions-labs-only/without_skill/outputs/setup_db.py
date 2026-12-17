"""Build the small sample "shop" database used by every lab.

Run it directly to (re)create shop.db next to this file:

    python3 setup_db.py

check.py and run_sql.py call build() themselves, so you rarely need to.
"""
import pathlib
import sqlite3

SCHEMA = """
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS orders;
DROP TABLE IF EXISTS customer_snapshots;

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    region      TEXT NOT NULL,
    signup_date TEXT NOT NULL          -- ISO date 'YYYY-MM-DD'
);

CREATE TABLE orders (
    order_id    INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL REFERENCES customers(customer_id),
    order_date  TEXT NOT NULL,         -- ISO date 'YYYY-MM-DD'
    amount      REAL NOT NULL,
    status      TEXT NOT NULL          -- 'complete' or 'refunded'
);

-- A raw "load" table, like the ones an ETL job appends to every night.
-- The same customer shows up many times; the newest row is the truth.
CREATE TABLE customer_snapshots (
    snapshot_id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL,
    email       TEXT NOT NULL,
    plan        TEXT NOT NULL,
    loaded_at   TEXT NOT NULL          -- ISO timestamp 'YYYY-MM-DD HH:MM'
);
"""

CUSTOMERS = [
    (1, "Alice", "North", "2026-01-05"),
    (2, "Bob",   "North", "2026-01-20"),
    (3, "Chen",  "South", "2026-02-02"),
    (4, "Dana",  "South", "2026-02-14"),
    (5, "Eli",   "East",  "2026-03-01"),
    (6, "Fay",   "East",  "2026-03-03"),
    (7, "Gus",   "West",  "2026-03-15"),
    (8, "Hana",  "West",  "2026-04-01"),   # never ordered
]

ORDERS = [
    (101, 1, "2026-01-10", 120.00, "complete"),
    (102, 2, "2026-01-22",  80.00, "complete"),
    (103, 1, "2026-02-03",  45.50, "complete"),
    (104, 3, "2026-02-05", 200.00, "complete"),
    (105, 4, "2026-02-15", 200.00, "complete"),
    (106, 2, "2026-02-20",  80.00, "refunded"),
    (107, 1, "2026-03-01", 300.00, "complete"),
    (108, 5, "2026-03-02",  60.00, "complete"),
    (109, 3, "2026-03-04", 150.00, "complete"),
    (110, 6, "2026-03-05",  60.00, "complete"),
    (111, 7, "2026-03-16",  95.00, "complete"),
    (112, 4, "2026-03-20",  40.00, "complete"),
    (113, 5, "2026-03-25", 220.00, "complete"),
    (114, 2, "2026-04-02", 130.00, "complete"),
    (115, 1, "2026-04-05",  75.00, "complete"),
    (116, 7, "2026-04-10",  95.00, "complete"),
    (117, 3, "2026-04-12", 180.00, "complete"),
    (118, 6, "2026-04-18",  60.00, "refunded"),
    (119, 5, "2026-04-22",  35.00, "complete"),
    (120, 4, "2026-05-01", 210.00, "complete"),
    (121, 2, "2026-05-03", 130.00, "complete"),
    (122, 7, "2026-05-09", 250.00, "complete"),
    (123, 1, "2026-05-15",  90.00, "complete"),
    (124, 3, "2026-05-20", 180.00, "complete"),
    (125, 6, "2026-05-20", 110.00, "complete"),
]

SNAPSHOTS = [
    (1, 1, "alice@old.example",  "free", "2026-01-05 08:00"),
    (2, 2, "bob@example.com",    "free", "2026-01-20 08:00"),
    (3, 3, "chen@example.com",   "free", "2026-02-02 08:00"),
    (4, 4, "dana@example.com",   "pro",  "2026-02-14 08:00"),
    (5, 1, "alice@new.example",  "pro",  "2026-03-01 08:00"),
    (6, 5, "eli@example.com",    "free", "2026-03-01 08:00"),
    (7, 5, "eli@example.com",    "free", "2026-03-01 08:00"),  # duplicate load!
    (8, 3, "chen@example.com",   "pro",  "2026-04-01 08:00"),
    (9, 6, "fay@example.com",    "free", "2026-03-03 08:00"),
    (10, 3, "chen@work.example", "pro",  "2026-05-10 08:00"),
    (11, 6, "fay@example.com",   "team", "2026-05-12 08:00"),
]


def build(conn: sqlite3.Connection) -> sqlite3.Connection:
    conn.executescript(SCHEMA)
    conn.executemany("INSERT INTO customers VALUES (?,?,?,?)", CUSTOMERS)
    conn.executemany("INSERT INTO orders VALUES (?,?,?,?,?)", ORDERS)
    conn.executemany("INSERT INTO customer_snapshots VALUES (?,?,?,?,?)", SNAPSHOTS)
    conn.commit()
    return conn


def connect_fresh() -> sqlite3.Connection:
    """A brand-new in-memory copy of the data (nothing you do can break it)."""
    return build(sqlite3.connect(":memory:"))


if __name__ == "__main__":
    major, minor, *_ = map(int, sqlite3.sqlite_version.split("."))
    if (major, minor) < (3, 25):
        raise SystemExit(f"SQLite {sqlite3.sqlite_version} is too old: window functions need 3.25+")
    path = pathlib.Path(__file__).with_name("shop.db")
    path.unlink(missing_ok=True)
    build(sqlite3.connect(path)).close()
    print(f"Created {path} (SQLite {sqlite3.sqlite_version})")
