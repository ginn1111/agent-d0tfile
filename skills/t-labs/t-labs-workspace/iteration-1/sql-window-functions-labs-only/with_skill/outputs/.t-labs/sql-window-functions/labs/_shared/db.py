"""Build a fresh in-memory copy of the lab database and format result tables."""
import sqlite3
from pathlib import Path

SHARED = Path(__file__).resolve().parent


def connect():
    """Return a new in-memory connection loaded with shop.sql."""
    conn = sqlite3.connect(":memory:")
    conn.executescript((SHARED / "shop.sql").read_text())
    return conn


def run_query(conn, sql):
    """Run one SELECT; return (column_names, rows)."""
    cur = conn.execute(sql)
    cols = [d[0] for d in cur.description] if cur.description else []
    return cols, [tuple(r) for r in cur.fetchall()]


def format_table(cols, rows, mark=None):
    """Plain-text table. `mark` is a set of row indexes to flag with '>>'."""
    mark = mark or set()
    cells = [[str(c) for c in cols]] + [["NULL" if v is None else str(v) for v in r] for r in rows]
    widths = [max(len(row[i]) if i < len(row) else 0 for row in cells) for i in range(max(len(r) for r in cells))]
    out = []
    for n, row in enumerate(cells):
        prefix = "   " if n == 0 else (">> " if (n - 1) in mark else "   ")
        out.append(prefix + " | ".join(v.ljust(widths[i]) for i, v in enumerate(row)))
        if n == 0:
            out.append("   " + "-+-".join("-" * w for w in widths))
    if len(cells) == 1:
        out.append("   (no rows)")
    return "\n".join(out)
