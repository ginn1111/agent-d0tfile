"""Check for lab 02-ranking.

Usage:
    python3 check.py                      # checks this folder
    python3 check.py ../solutions/02-ranking   # checks another folder
Exit code 0 = all queries match, 1 = at least one does not.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import check_folder  # noqa: E402

# (file, hint, expected columns, expected rows in order)
TASKS = [('q1.sql',
  'ROW_NUMBER() OVER (ORDER BY amount DESC, sale_id): the second ORDER BY key breaks ties so the '
  'numbering is deterministic.',
  ['sale_id', 'amount', 'rn'],
  [(12, 400, 1),
   (8, 350, 2),
   (3, 300, 3),
   (6, 300, 4),
   (13, 210, 5),
   (2, 200, 6),
   (5, 200, 7),
   (4, 150, 8),
   (10, 150, 9),
   (1, 120, 10),
   (11, 120, 11),
   (7, 90, 12),
   (9, 80, 13),
   (14, 75, 14)]),
 ('q2.sql',
  'Ties share a RANK and leave a gap after; DENSE_RANK leaves no gap; ROW_NUMBER never ties (break '
  'ties with sale_id). All three PARTITION BY region.',
  ['sale_id', 'region', 'amount', 'rnk', 'dense_rnk', 'rn'],
  [(3, 'North', 300, 1, 1, 1),
   (6, 'North', 300, 1, 1, 2),
   (13, 'North', 210, 3, 2, 3),
   (1, 'North', 120, 4, 3, 4),
   (9, 'North', 80, 5, 4, 5),
   (8, 'South', 350, 1, 1, 1),
   (2, 'South', 200, 2, 2, 2),
   (5, 'South', 200, 2, 2, 3),
   (11, 'South', 120, 4, 3, 4),
   (14, 'South', 75, 5, 4, 5),
   (12, 'West', 400, 1, 1, 1),
   (4, 'West', 150, 2, 2, 2),
   (10, 'West', 150, 2, 2, 3),
   (7, 'West', 90, 4, 3, 4)])]

if __name__ == "__main__":
    sys.exit(check_folder(HERE, TASKS))
