# Lab 05 components

| File | What it is | Edit it? |
|---|---|---|
| `README.md` | objective, concepts, the FastAPI `def` vs `async def` table, task, questions | no |
| `bridge.py` | your answer goes here: `run_blocking`, `handle_request`. `python3 bridge.py` runs a demo | yes |
| `check.py` | checks results, which thread ran the blocking call, timing, and that a heartbeat coroutine keeps ticking | no |
| `../_shared/checklib.py` | loads your file, prints PASS/FAIL with expected vs got | no |
| `../_shared/fakes.py` | `FakeBlockingClient` (sync, `time.sleep`-based "DB driver"), `FakeAsyncService`, `Heartbeat` | no |

_Updated: 2026-12-17_
