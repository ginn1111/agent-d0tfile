"""Check your exercise answers.

    python3 check.py              # check every exercise
    python3 check.py 3            # check lab 3 only
    python3 check.py 3 2          # check lab 3, exercise 2
    python3 check.py 3 2 --show   # ...and print the expected result (spoiler!)

Your query must return the same rows, in the same order, with the same number
of columns as the reference answer. Column names don't matter. Numbers are
compared rounded to 2 decimals.
"""
import pathlib
import sqlite3
import sys

from run_sql import print_table
from setup_db import connect_fresh

ROOT = pathlib.Path(__file__).parent
TODO_MARK = "-- TODO"


def norm(rows):
    return [tuple(round(v, 2) if isinstance(v, float) else v for v in r) for r in rows]


def query(sql):
    conn = connect_fresh()
    cur = conn.execute(sql)
    return [d[0] for d in (cur.description or [])], norm(cur.fetchall())


def check_one(ex_path: pathlib.Path, show: bool) -> str:
    rel = ex_path.relative_to(ROOT)
    sol_path = ROOT / "solutions" / ex_path.parent.name / ex_path.name
    sql = ex_path.read_text()
    if TODO_MARK in sql:
        print(f"[ todo ] {rel}  (remove the '{TODO_MARK}' line when you've written your query)")
        if show:
            print("  expected result:")
            print_table(connect_fresh().execute(sol_path.read_text()))
        return "todo"
    _, expected = query(sol_path.read_text())
    try:
        cols, got = query(sql)
    except sqlite3.Error as e:
        print(f"[ FAIL ] {rel}  SQL error: {e}")
        return "fail"
    problem = None
    exp_ncols = len(expected[0]) if expected else 0
    got_ncols = len(cols)
    if got_ncols != exp_ncols:
        problem = f"expected {exp_ncols} columns, got {got_ncols} ({', '.join(cols)})"
    elif len(got) != len(expected):
        problem = f"expected {len(expected)} rows, got {len(got)}"
    elif got != expected:
        if sorted(got, key=repr) == sorted(expected, key=repr):
            problem = "right rows, wrong order -- check your final ORDER BY"
        else:
            i = next(i for i, (a, b) in enumerate(zip(got, expected)) if a != b)
            problem = f"row {i + 1} differs: got {got[i]}, expected {expected[i]}"
    if problem:
        print(f"[ FAIL ] {rel}  {problem}")
    else:
        print(f"[  OK  ] {rel}")
    if show:
        print("  expected result:")
        print_table(connect_fresh().execute(sol_path.read_text()))
    return "fail" if problem else "ok"


def main(argv):
    show = "--show" in argv
    args = [a for a in argv if a != "--show"]
    lab = f"lab{int(args[0]):02d}" if args else "lab*"
    ex = f"ex{int(args[1])}.sql" if len(args) > 1 else "ex*.sql"
    files = sorted((ROOT / "exercises").glob(f"{lab}/{ex}"))
    if not files:
        raise SystemExit(f"No exercise files match exercises/{lab}/{ex}")
    results = [check_one(f, show) for f in files]
    print(f"\n{results.count('ok')} passed, {results.count('fail')} failed, {results.count('todo')} not started")
    return 1 if "fail" in results else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
