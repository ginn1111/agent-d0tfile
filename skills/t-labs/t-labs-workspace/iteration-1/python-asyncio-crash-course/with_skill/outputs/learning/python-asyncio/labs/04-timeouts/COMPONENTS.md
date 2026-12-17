# Lab 04 components

| File | What it is | Edit it? |
|---|---|---|
| `README.md` | objective, concepts, task, questions | no |
| `deadline.py` | your answer goes here: `fetch_with_timeout`, `fetch_all_within`, `guarded`. `python3 deadline.py` runs a demo | yes |
| `check.py` | checks fallback values, timing, that slow fetches really get cancelled, and that `guarded` releases without swallowing cancellation | no |
| `../_shared/checklib.py` | loads your file, prints PASS/FAIL with expected vs got | no |
| `../_shared/fakes.py` | `FakeAsyncService`: records which fetches were cancelled (`.cancelled`) | no |

_Updated: 2026-12-17_
