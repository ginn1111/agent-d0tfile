"""Run a .sql file (or a quoted query) against the lab database and print the result.

Usage, from inside any lab folder:
    python3 ../_shared/run.py q1.sql
    python3 ../_shared/run.py "SELECT * FROM sales LIMIT 3"
"""
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from db import connect, format_table, run_query  # noqa: E402


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    arg = sys.argv[1]
    sql = Path(arg).read_text() if arg.endswith(".sql") else arg
    try:
        cols, rows = run_query(connect(), sql)
    except sqlite3.Error as e:
        print(f"SQLite error: {e}")
        return 1
    print(format_table(cols, rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
