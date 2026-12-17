"""Check for lab 03-top-n-per-group.

Usage:
    python3 check.py                      # checks this folder
    python3 check.py ../solutions/03-top-n-per-group   # checks another folder
Exit code 0 = all queries match, 1 = at least one does not.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import check_folder  # noqa: E402

# (file, hint, expected columns, expected rows in order)
TASKS = [('q1.sql',
  "Number each customer's rows newest-first (ORDER BY updated_at DESC) in a CTE, then keep rn = 1 "
  'in the outer query.',
  ['customer_id', 'updated_at', 'email', 'plan'],
  [(101, '2024-03-01', 'a@new.example', 'pro'),
   (102, '2024-01-20', 'b@example.com', 'pro'),
   (103, '2024-02-28', 'c@example.com', 'team'),
   (104, '2024-03-03', 'd@new.example', 'free')]),
 ('q2.sql',
  'Number rows per region by amount DESC, sale_id in a CTE, then keep rn <= 2.',
  ['region', 'sale_id', 'amount'],
  [('North', 3, 300),
   ('North', 6, 300),
   ('South', 8, 350),
   ('South', 2, 200),
   ('West', 12, 400),
   ('West', 4, 150)])]

if __name__ == "__main__":
    sys.exit(check_folder(HERE, TASKS))
