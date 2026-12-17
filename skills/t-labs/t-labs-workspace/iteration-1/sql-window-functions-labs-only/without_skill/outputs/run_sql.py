"""Run SQL against a fresh copy of the sample data and print a table.

    python3 run_sql.py "SELECT * FROM orders LIMIT 5"
    python3 run_sql.py exercises/lab02/ex1.sql
    python3 run_sql.py            # interactive: type SQL, end with ';', blank line + Ctrl-D to quit
"""
import pathlib
import sqlite3
import sys

from setup_db import connect_fresh


def fmt(v):
    if v is None:
        return "NULL"
    if isinstance(v, float):
        return f"{v:.2f}"
    return str(v)


def print_table(cur):
    if cur.description is None:
        print("(statement ran, no result set)")
        return
    headers = [d[0] for d in cur.description]
    rows = [[fmt(v) for v in r] for r in cur.fetchall()]
    widths = [max(len(h), *(len(r[i]) for r in rows)) if rows else len(h) for i, h in enumerate(headers)]
    line = " | ".join(h.ljust(w) for h, w in zip(headers, widths))
    print(line)
    print("-+-".join("-" * w for w in widths))
    for r in rows:
        print(" | ".join(c.ljust(w) for c, w in zip(r, widths)))
    print(f"({len(rows)} row{'s' if len(rows) != 1 else ''})")


def run(conn, sql):
    try:
        print_table(conn.execute(sql))
    except sqlite3.Error as e:
        print(f"SQL error: {e}")


def main():
    conn = connect_fresh()
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        p = pathlib.Path(arg)
        sql = p.read_text() if p.suffix == ".sql" and p.exists() else arg
        run(conn, sql)
        return
    print("Type SQL ending with ';'. Ctrl-D to quit.")
    buf = ""
    for line in sys.stdin:
        buf += line
        if sqlite3.complete_statement(buf):
            run(conn, buf)
            buf = ""


if __name__ == "__main__":
    main()
