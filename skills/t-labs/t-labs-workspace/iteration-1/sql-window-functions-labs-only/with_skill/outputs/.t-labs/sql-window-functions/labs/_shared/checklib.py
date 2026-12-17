"""Shared check logic: run each qN.sql in a folder and compare with expected rows."""
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from db import connect, format_table, run_query  # noqa: E402


def _norm(v):
    # 300 and 300.0 should compare equal; keep 2 decimals for averages.
    if isinstance(v, float):
        return round(v, 2)
    return v


def check_folder(default_dir, tasks):
    """tasks: list of (filename, hint, expected_cols, expected_rows).

    Folder to check = argv[1] if given, else default_dir.
    Returns the process exit code: 0 if every task matches, 1 otherwise.
    """
    folder = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(default_dir)
    print(f"Checking {folder}\n")
    passed = 0
    for fname, hint, exp_cols, exp_rows in tasks:
        path = folder / fname
        print(f"== {fname}")
        if not path.exists():
            print(f"   FAIL: {path} not found.\n")
            continue
        try:
            cols, rows = run_query(connect(), path.read_text())
        except sqlite3.Error as e:
            print(f"   FAIL: SQLite error: {e}\n")
            continue
        got = [tuple(_norm(v) for v in r) for r in rows]
        exp = [tuple(_norm(v) for v in r) for r in exp_rows]
        problems = []
        if [c.lower() for c in cols] != [c.lower() for c in exp_cols]:
            problems.append(f"columns: expected {exp_cols}, got {cols}")
        if got != exp:
            if len(got) != len(exp):
                problems.append(f"row count: expected {len(exp)}, got {len(got)}")
            else:
                problems.append("some rows differ (marked >>)")
        if not problems:
            print("   PASS\n")
            passed += 1
            continue
        bad = {i for i in range(max(len(got), len(exp)))
               if i >= len(got) or i >= len(exp) or got[i] != exp[i]}
        print("   FAIL: " + "; ".join(problems))
        print("   Expected:")
        print(format_table(exp_cols, exp, bad))
        print("   Got:")
        print(format_table(cols, got, bad))
        print(f"   Hint: {hint}\n")
    total = len(tasks)
    print(f"{passed}/{total} passed")
    return 0 if passed == total else 1
