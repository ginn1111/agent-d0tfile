Your asyncio crash course is in `./learning/asyncio-crash-course/`. It needs Python 3.11+ and nothing else: no installs, and no FastAPI needed for the labs.

**What's in it**
- `README.md`: where to start. It has the roadmap, how to run the labs, and a 6-question self-check.
- `concepts.md`: the explanations, written from a sync-Flask point of view. Sections cover: the event-loop mental model → coroutines/`await`/`asyncio.run` → tasks and cancellation → `gather`/`TaskGroup`/`Semaphore` → timeouts (`asyncio.timeout`, `wait_for`, retries, first-responder, deadlines) → blocking calls, `to_thread`, and FastAPI `def` vs `async def`.
- `labs/lab01`–`lab05`: one lab per section. Each lab has a `README.md`, an `exercise.py` you edit, a `check.py` that grades it, and a commented `solution.py`.
- `cheatsheet.md`: an API table on one screen, a Flask→FastAPI translation table, the 8 mistakes reviewers catch most often, and the answers to the self-check.

**How you'll use it**
```bash
cd learning/asyncio-crash-course
python3 labs/lab01_coroutines/check.py      # PASS / FAIL / TODO per exercise
```
The checkers time your code, and some run a "ticker" task next to it. So code that returns the right value but runs sequentially, or blocks the event loop, still fails. Labs 1 and 5 each include a bug-hunt exercise that fails until you fix it. Plan on about 3–4 hours in total.

**What I verified**
- All five reference solutions pass. I ran each one 25 times with no flaky failures.
- All five untouched exercise files fail.
- I put typical mistakes into the solutions on purpose, such as sequential awaits, swallowing `CancelledError`, and using `gather` where `TaskGroup` belongs. The checkers caught every one. That testing also found two holes in my own checkers, and I fixed both.
- The runnable snippets in the notes produce the output the text describes.

**Not verified:** `labs/lab05_blocking/fastapi_demo.py` is an optional demo of the four ways to write a FastAPI endpoint, and I haven't run it. FastAPI isn't installed here, so I only checked that the file compiles. Its README has the `pip install` and `curl` steps to try it yourself.

Commands and exit codes are in `run_log.md`. Ping me when you want to go through it. Starting with lab 5 and how your new service is set up would be a good place to begin.
