"""Tiny helper used by every lab's check.py.

You never need to edit this file. It loads your solution file, runs each
check case, prints PASS/FAIL with "expected" next to "got", and exits 0 only
if every case passed.
"""
import asyncio
import importlib.util
import inspect
import sys
import time
import traceback
import uuid
from pathlib import Path


def target_folder(default: Path) -> Path:
    """Folder to check: the first CLI argument, or the lab folder itself."""
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).resolve()
    return default


def load_module(folder: Path, filename: str):
    """Import `folder/filename` as a fresh module, or exit with a clear message."""
    path = folder / filename
    if not path.exists():
        print(f"FAIL  could not find {path}")
        print(f"      expected: a file named {filename} in {folder}")
        sys.exit(2)
    name = f"learner_{path.stem}_{uuid.uuid4().hex[:8]}"
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except Exception:
        print(f"FAIL  importing {path} raised an error:")
        traceback.print_exc()
        sys.exit(2)
    return module


def show(value) -> str:
    """repr() that makes the classic 'forgot await' value easy to spot."""
    if inspect.iscoroutine(value):
        value.close()  # silence 'never awaited' noise; we report it ourselves
        return f"<coroutine object {value.__qualname__}>  <- did you forget `await`?"
    if isinstance(value, dict):
        return "{" + ", ".join(f"{k!r}: {show(v)}" for k, v in value.items()) + "}"
    if isinstance(value, (list, tuple)):
        inner = ", ".join(show(v) for v in value)
        return f"[{inner}]" if isinstance(value, list) else f"({inner}{',' if len(value) == 1 else ''})"
    return repr(value)


class Checker:
    def __init__(self, title: str, folder: Path):
        self.title = title
        self.folder = folder
        self.passed = 0
        self.failed = 0
        print(f"== {title} ==")
        print(f"checking: {folder}\n")

    def case(self, name: str, fn):
        """Run one case. `fn()` returns (ok, expected, got) as (bool, str, str)."""
        try:
            ok, expected, got = fn()
        except NotImplementedError:
            ok, expected, got = False, "(see README)", "NotImplementedError: the stub is not filled in yet"
        except Exception as exc:  # report the learner's exception instead of crashing
            ok, expected, got = False, "(see README)", f"{type(exc).__name__}: {exc}"
        if ok:
            self.passed += 1
            print(f"PASS  {name}")
        else:
            self.failed += 1
            print(f"FAIL  {name}")
            print(f"      expected: {expected}")
            print(f"      got:      {got}")

    def finish(self):
        total = self.passed + self.failed
        print(f"\n{self.passed}/{total} cases passed.")
        if self.failed:
            print("Not there yet. Read the FAIL lines above, edit your file, run the check again.")
            sys.exit(1)
        print("All cases passed. Now answer the questions at the end of README.md.")
        sys.exit(0)


def run_timed(coro):
    """Run `coro` with asyncio.run and return (result, elapsed_seconds)."""
    start = time.perf_counter()
    result = asyncio.run(coro)
    return result, time.perf_counter() - start
