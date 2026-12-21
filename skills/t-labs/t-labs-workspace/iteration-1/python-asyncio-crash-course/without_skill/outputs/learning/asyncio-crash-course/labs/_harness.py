"""Tiny self-check harness shared by every lab. Standard library only.

Each lab's check.py does:

    from _harness import load_target, Checker
    mod = load_target(__file__)          # exercise.py, or solution.py with --solution
    c = Checker()
    @c.case("1. description")
    async def _(): ...
    c.run()

Results per case: PASS, FAIL (with the reason), or TODO (you haven't
implemented it yet -- the stub still raises NotImplementedError).
Exit code is 0 only when every case passes.
"""

from __future__ import annotations

import asyncio
import importlib.util
import inspect
import sys
import time
import traceback
from pathlib import Path


def load_target(check_file: str):
    """Import exercise.py (default) or solution.py (--solution) next to check.py."""
    here = Path(check_file).resolve().parent
    name = "solution" if "--solution" in sys.argv else "exercise"
    path = here / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"{here.name}_{name}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    print(f"Checking {path.relative_to(here.parent.parent)}\n")
    return mod


class Timer:
    """`with Timer() as t: ...` then read t.elapsed (seconds)."""

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, *exc):
        self.elapsed = time.perf_counter() - self.start
        return False


class Checker:
    def __init__(self):
        self.cases = []

    def case(self, title: str):
        def deco(fn):
            self.cases.append((title, fn))
            return fn
        return deco

    def run(self):
        passed = failed = todo = 0
        verbose = "-v" in sys.argv
        for title, fn in self.cases:
            try:
                if inspect.iscoroutinefunction(fn):
                    asyncio.run(fn())
                else:
                    fn()
            except NotImplementedError:
                todo += 1
                print(f"  TODO  {title}")
            except AssertionError as e:
                failed += 1
                print(f"  FAIL  {title}\n        -> {e}")
                if verbose:
                    traceback.print_exc()
            except Exception as e:  # noqa: BLE001 - we want to report anything
                failed += 1
                print(f"  FAIL  {title}\n        -> {type(e).__name__}: {e}")
                if verbose:
                    traceback.print_exc()
            else:
                passed += 1
                print(f"  PASS  {title}")
        total = len(self.cases)
        print(f"\n{passed}/{total} passed, {failed} failed, {todo} todo")
        if passed == total:
            print("All green. On to the next lab.")
        else:
            print("Tip: run with -v for full tracebacks.")
        sys.exit(0 if passed == total else 1)
