import sys, pprint
from pathlib import Path
LABS = Path(sys.argv[1])
sys.path.insert(0, str(LABS / "_shared"))
from db import connect, run_query

HINTS = {
 "01-over-and-partition": {
  "q1.sql": "An empty OVER () makes the whole result one window, so every row sees the same total. Don't use GROUP BY: it collapses the rows.",
  "q2.sql": "Use OVER (PARTITION BY region) so each row only sees rows from its own region.",
  "q3.sql": "Subtract AVG(amount) OVER (PARTITION BY region) from amount, then ROUND(..., 2).",
 },
 "02-ranking": {
  "q1.sql": "ROW_NUMBER() OVER (ORDER BY amount DESC, sale_id): the second ORDER BY key breaks ties so the numbering is deterministic.",
  "q2.sql": "Ties share a RANK and leave a gap after; DENSE_RANK leaves no gap; ROW_NUMBER never ties (break ties with sale_id). All three PARTITION BY region.",
 },
 "03-top-n-per-group": {
  "q1.sql": "Number each customer's rows newest-first (ORDER BY updated_at DESC) in a CTE, then keep rn = 1 in the outer query.",
  "q2.sql": "Number rows per region by amount DESC, sale_id in a CTE, then keep rn <= 2.",
 },
 "04-lag-lead": {
  "q1.sql": "LAG(revenue) OVER (ORDER BY day) is the previous day's value; the first day has no previous row, so it is NULL.",
  "q2.sql": "LEAD looks forward. PARTITION BY rep so a rep's last sale gets NULL instead of someone else's date.",
 },
 "05-running-totals-frames": {
  "q1.sql": "SUM(revenue) OVER (ORDER BY day) accumulates from the first day up to the current one.",
  "q2.sql": "Use a ROWS frame: ROWS BETWEEN 2 PRECEDING AND CURRENT ROW, then ROUND(..., 2).",
  "q3.sql": "Rows with the same sale_date are 'peers'; the default RANGE frame adds all peers at once. Use a ROWS frame, or add sale_id to the window ORDER BY.",
  "q4.sql": "Combine PARTITION BY region with the row-by-row running total from q3.",
 },
}
TEMPLATE = '''"""Check for lab {lab}.

Usage:
    python3 check.py                      # checks this folder
    python3 check.py ../solutions/{lab}   # checks another folder
Exit code 0 = all queries match, 1 = at least one does not.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import check_folder  # noqa: E402

# (file, hint, expected columns, expected rows in order)
TASKS = {tasks}

if __name__ == "__main__":
    sys.exit(check_folder(HERE, TASKS))
'''
for lab, hints in HINTS.items():
    tasks = []
    for f, h in hints.items():
        cols, rows = run_query(connect(), (LABS / "solutions" / lab / f).read_text())
        tasks.append((f, h, cols, rows))
    (LABS / lab / "check.py").write_text(TEMPLATE.format(lab=lab, tasks=pprint.pformat(tasks, width=100, sort_dicts=False)))
    print("wrote", lab)
