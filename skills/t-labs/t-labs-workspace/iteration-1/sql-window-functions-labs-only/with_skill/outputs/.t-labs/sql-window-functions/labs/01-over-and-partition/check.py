"""Check for lab 01-over-and-partition.

Usage:
    python3 check.py                      # checks this folder
    python3 check.py ../solutions/01-over-and-partition   # checks another folder
Exit code 0 = all queries match, 1 = at least one does not.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import check_folder  # noqa: E402

# (file, hint, expected columns, expected rows in order)
TASKS = [('q1.sql',
  "An empty OVER () makes the whole result one window, so every row sees the same total. Don't use "
  'GROUP BY: it collapses the rows.',
  ['sale_id', 'amount', 'grand_total'],
  [(1, 120, 2745),
   (2, 200, 2745),
   (3, 300, 2745),
   (4, 150, 2745),
   (5, 200, 2745),
   (6, 300, 2745),
   (7, 90, 2745),
   (8, 350, 2745),
   (9, 80, 2745),
   (10, 150, 2745),
   (11, 120, 2745),
   (12, 400, 2745),
   (13, 210, 2745),
   (14, 75, 2745)]),
 ('q2.sql',
  'Use OVER (PARTITION BY region) so each row only sees rows from its own region.',
  ['sale_id', 'region', 'amount', 'region_total', 'region_sales'],
  [(1, 'North', 120, 1010, 5),
   (2, 'South', 200, 945, 5),
   (3, 'North', 300, 1010, 5),
   (4, 'West', 150, 790, 4),
   (5, 'South', 200, 945, 5),
   (6, 'North', 300, 1010, 5),
   (7, 'West', 90, 790, 4),
   (8, 'South', 350, 945, 5),
   (9, 'North', 80, 1010, 5),
   (10, 'West', 150, 790, 4),
   (11, 'South', 120, 945, 5),
   (12, 'West', 400, 790, 4),
   (13, 'North', 210, 1010, 5),
   (14, 'South', 75, 945, 5)]),
 ('q3.sql',
  'Subtract AVG(amount) OVER (PARTITION BY region) from amount, then ROUND(..., 2).',
  ['sale_id', 'region', 'amount', 'diff_from_region_avg'],
  [(1, 'North', 120, -82.0),
   (2, 'South', 200, 11.0),
   (3, 'North', 300, 98.0),
   (4, 'West', 150, -47.5),
   (5, 'South', 200, 11.0),
   (6, 'North', 300, 98.0),
   (7, 'West', 90, -107.5),
   (8, 'South', 350, 161.0),
   (9, 'North', 80, -122.0),
   (10, 'West', 150, -47.5),
   (11, 'South', 120, -69.0),
   (12, 'West', 400, 202.5),
   (13, 'North', 210, 8.0),
   (14, 'South', 75, -114.0)])]

if __name__ == "__main__":
    sys.exit(check_folder(HERE, TASKS))
