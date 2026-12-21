"""Lab 00 health check: is this machine ready for the window-function labs?

Usage (from labs/00-setup):  python3 check.py
Exit code 0 = ready, 1 = something needs fixing (the fix is printed).
"""
import sys
from pathlib import Path

MIN_PYTHON = (3, 8)
MIN_SQLITE = (3, 25, 0)   # first SQLite release with window functions
SHARED = Path(__file__).resolve().parent.parent / "_shared"

results = []  # (ok, label, detail, fix)


def record(ok, label, detail, fix=""):
    results.append((ok, label, detail, fix))


# 1. Python version
py = sys.version_info[:3]
record(py >= MIN_PYTHON, "Python >= 3.8", "found " + ".".join(map(str, py)),
       "Install Python 3.8+ from https://www.python.org/downloads/ (or your OS package manager) "
       "and run this check with that interpreter, e.g. python3.12 check.py")

# 2. sqlite3 module
try:
    import sqlite3
except ImportError as e:
    sqlite3 = None
    record(False, "sqlite3 module importable", f"import failed: {e}",
           "Your Python was built without SQLite. Install a Python that includes it: the python.org "
           "installers do; on Debian/Ubuntu `sudo apt install python3` (system Python) or, when building "
           "Python yourself, install libsqlite3-dev first and rebuild.")
else:
    record(True, "sqlite3 module importable", "ok")

# 3. SQLite library version
if sqlite3 is not None:
    ver = tuple(sqlite3.sqlite_version_info)
    record(ver >= MIN_SQLITE, "SQLite library >= 3.25.0 (window functions)",
           f"found {sqlite3.sqlite_version}",
           "Python is linked against an SQLite older than 3.25.0, which has no window functions. "
           "Use a newer Python (any python.org build of 3.8+ bundles a recent SQLite on Windows/macOS), "
           "or upgrade the system libsqlite3 (e.g. `sudo apt install libsqlite3-0`) and re-run.")

# 4. Shared dataset + smoke test
if sqlite3 is not None and all(r[0] for r in results):
    try:
        sys.path.insert(0, str(SHARED))
        from db import connect
        conn = connect()
        counts = {t: conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
                  for t in ("sales", "daily_revenue", "customer_updates")}
        expected = {"sales": 14, "daily_revenue": 10, "customer_updates": 8}
        record(counts == expected, "shared dataset loads", f"row counts {counts}",
               f"labs/_shared/shop.sql looks modified or truncated (expected {expected}). "
               "Restore the original file.")
        row = conn.execute(
            "SELECT sale_id, ROW_NUMBER() OVER (ORDER BY amount DESC, sale_id) "
            "FROM sales ORDER BY 2 LIMIT 1").fetchone()
        record(row == (12, 1), "smoke test: ROW_NUMBER() OVER (...) runs",
               f"top sale = {row}", "Window query gave an unexpected result; check the SQLite version above.")
    except Exception as e:  # noqa: BLE001 - report anything as a failed check
        record(False, "shared dataset loads", f"error: {e}",
               f"Make sure {SHARED} exists with db.py and shop.sql (run this from labs/00-setup).")

failed = 0
for ok, label, detail, fix in results:
    print(f"[{'PASS' if ok else 'FAIL'}] {label}: {detail}")
    if not ok:
        failed += 1
        print(f"       fix: {fix}")
print("\nReady for Lab 01." if not failed else f"\n{failed} check(s) failed. Apply the fix(es) above and re-run.")
sys.exit(0 if not failed else 1)
