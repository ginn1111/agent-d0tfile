#!/usr/bin/env bash
# Runs every verification for the labs and prints "EXIT=<code>" after each command.
T="$(cd "$(dirname "$0")/.." && pwd)/.t-labs/sql-window-functions/labs"
W="$(cd "$(dirname "$0")" && pwd)/wrong-answers"
run(){ echo "\$ (cd ${PWD#$T/}) $*"; "$@"; echo "EXIT=$?"; echo; }
cd "$T/00-setup"
run python3 --version
run python3 -c "import sqlite3; print(sqlite3.sqlite_version)"
run python3 ../_shared/run.py "SELECT sale_id, amount, ROW_NUMBER() OVER (ORDER BY amount DESC, sale_id) AS rn FROM sales ORDER BY rn LIMIT 3"
run python3 check.py
run python3 -c "import sqlite3,runpy; sqlite3.sqlite_version='3.22.0'; sqlite3.sqlite_version_info=(3,22,0); runpy.run_path('check.py', run_name='__main__')"
run python3 -c "import sys,runpy; sys.modules['sqlite3']=None; runpy.run_path('check.py', run_name='__main__')"
for lab in 01-over-and-partition 02-ranking 03-top-n-per-group 04-lag-lead 05-running-totals-frames; do
  cd "$T/$lab"
  echo "################ $lab"
  run python3 check.py ../solutions/$lab
  run python3 check.py
  run python3 check.py "$W/$lab"
done
