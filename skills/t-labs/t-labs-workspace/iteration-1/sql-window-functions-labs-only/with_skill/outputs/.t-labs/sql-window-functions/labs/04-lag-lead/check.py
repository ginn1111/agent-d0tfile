"""Check for lab 04-lag-lead.

Usage:
    python3 check.py                      # checks this folder
    python3 check.py ../solutions/04-lag-lead   # checks another folder
Exit code 0 = all queries match, 1 = at least one does not.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import check_folder  # noqa: E402

# (file, hint, expected columns, expected rows in order)
TASKS = [('q1.sql',
  "LAG(revenue) OVER (ORDER BY day) is the previous day's value; the first day has no previous "
  'row, so it is NULL.',
  ['day', 'revenue', 'prev_revenue', 'change'],
  [('2024-03-01', 500, None, None),
   ('2024-03-02', 420, 500, -80),
   ('2024-03-03', 610, 420, 190),
   ('2024-03-04', 380, 610, -230),
   ('2024-03-05', 450, 380, 70),
   ('2024-03-06', 700, 450, 250),
   ('2024-03-07', 520, 700, -180),
   ('2024-03-08', 300, 520, -220),
   ('2024-03-09', 640, 300, 340),
   ('2024-03-10', 590, 640, -50)]),
 ('q2.sql',
  "LEAD looks forward. PARTITION BY rep so a rep's last sale gets NULL instead of someone else's "
  'date.',
  ['rep', 'sale_id', 'sale_date', 'next_sale_date'],
  [('Ana', 1, '2024-03-01', '2024-03-03'),
   ('Ana', 6, '2024-03-03', '2024-03-07'),
   ('Ana', 13, '2024-03-07', None),
   ('Ben', 2, '2024-03-01', '2024-03-03'),
   ('Ben', 5, '2024-03-03', '2024-03-07'),
   ('Ben', 14, '2024-03-07', None),
   ('Cara', 3, '2024-03-02', '2024-03-05'),
   ('Cara', 9, '2024-03-05', None),
   ('Dev', 4, '2024-03-02', '2024-03-05'),
   ('Dev', 10, '2024-03-05', None),
   ('Eli', 7, '2024-03-04', '2024-03-06'),
   ('Eli', 12, '2024-03-06', None),
   ('Fay', 8, '2024-03-04', '2024-03-06'),
   ('Fay', 11, '2024-03-06', None)])]

if __name__ == "__main__":
    sys.exit(check_folder(HERE, TASKS))
