"""Check for lab 05-running-totals-frames.

Usage:
    python3 check.py                      # checks this folder
    python3 check.py ../solutions/05-running-totals-frames   # checks another folder
Exit code 0 = all queries match, 1 = at least one does not.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import check_folder  # noqa: E402

# (file, hint, expected columns, expected rows in order)
TASKS = [('q1.sql',
  'SUM(revenue) OVER (ORDER BY day) accumulates from the first day up to the current one.',
  ['day', 'revenue', 'running_total'],
  [('2024-03-01', 500, 500),
   ('2024-03-02', 420, 920),
   ('2024-03-03', 610, 1530),
   ('2024-03-04', 380, 1910),
   ('2024-03-05', 450, 2360),
   ('2024-03-06', 700, 3060),
   ('2024-03-07', 520, 3580),
   ('2024-03-08', 300, 3880),
   ('2024-03-09', 640, 4520),
   ('2024-03-10', 590, 5110)]),
 ('q2.sql',
  'Use a ROWS frame: ROWS BETWEEN 2 PRECEDING AND CURRENT ROW, then ROUND(..., 2).',
  ['day', 'revenue', 'moving_avg_3'],
  [('2024-03-01', 500, 500.0),
   ('2024-03-02', 420, 460.0),
   ('2024-03-03', 610, 510.0),
   ('2024-03-04', 380, 470.0),
   ('2024-03-05', 450, 480.0),
   ('2024-03-06', 700, 510.0),
   ('2024-03-07', 520, 556.67),
   ('2024-03-08', 300, 506.67),
   ('2024-03-09', 640, 486.67),
   ('2024-03-10', 590, 510.0)]),
 ('q3.sql',
  "Rows with the same sale_date are 'peers'; the default RANGE frame adds all peers at once. Use a "
  'ROWS frame, or add sale_id to the window ORDER BY.',
  ['sale_id', 'sale_date', 'amount', 'running_total'],
  [(1, '2024-03-01', 120, 120),
   (2, '2024-03-01', 200, 320),
   (3, '2024-03-02', 300, 620),
   (4, '2024-03-02', 150, 770),
   (5, '2024-03-03', 200, 970),
   (6, '2024-03-03', 300, 1270),
   (7, '2024-03-04', 90, 1360),
   (8, '2024-03-04', 350, 1710),
   (9, '2024-03-05', 80, 1790),
   (10, '2024-03-05', 150, 1940),
   (11, '2024-03-06', 120, 2060),
   (12, '2024-03-06', 400, 2460),
   (13, '2024-03-07', 210, 2670),
   (14, '2024-03-07', 75, 2745)]),
 ('q4.sql',
  'Combine PARTITION BY region with the row-by-row running total from q3.',
  ['region', 'sale_id', 'sale_date', 'amount', 'region_running_total'],
  [('North', 1, '2024-03-01', 120, 120),
   ('North', 3, '2024-03-02', 300, 420),
   ('North', 6, '2024-03-03', 300, 720),
   ('North', 9, '2024-03-05', 80, 800),
   ('North', 13, '2024-03-07', 210, 1010),
   ('South', 2, '2024-03-01', 200, 200),
   ('South', 5, '2024-03-03', 200, 400),
   ('South', 8, '2024-03-04', 350, 750),
   ('South', 11, '2024-03-06', 120, 870),
   ('South', 14, '2024-03-07', 75, 945),
   ('West', 4, '2024-03-02', 150, 150),
   ('West', 7, '2024-03-04', 90, 240),
   ('West', 10, '2024-03-05', 150, 390),
   ('West', 12, '2024-03-06', 400, 790)])]

if __name__ == "__main__":
    sys.exit(check_folder(HERE, TASKS))
