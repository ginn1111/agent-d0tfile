"""Lab 00 health check: is this Python new enough for every lab?

Run:  python3 check.py      (no arguments)

Exits 0 if everything is fine. Otherwise prints what failed and how to fix it.

Testing hook (used to verify this check itself): set
TLABS_FAKE_PYTHON_VERSION=3.10.12 to pretend the interpreter is older.
"""
import asyncio
import os
import sys
import time

MIN = (3, 11)  # asyncio.timeout() was added in 3.11 (Lab 04)


def interpreter_version():
    fake = os.environ.get("TLABS_FAKE_PYTHON_VERSION")
    if fake:
        return tuple(int(p) for p in fake.split(".")[:3])
    return tuple(sys.version_info[:3])


def main():
    problems = []

    # 1. Runtime version
    version = interpreter_version()
    shown = ".".join(map(str, version))
    if version[:2] >= MIN:
        print(f"PASS  Python {shown} (need >= {MIN[0]}.{MIN[1]})  [{sys.executable}]")
    else:
        print(f"FAIL  Python {shown} (need >= {MIN[0]}.{MIN[1]})  [{sys.executable}]")
        problems.append(
            "Install Python 3.11 or newer (e.g. `sudo apt install python3.12`, "
            "`brew install python@3.12`, or `uv python install 3.12`) and run "
            "the labs with that interpreter, e.g. `python3.12 check.py`."
        )

    # 2. The stdlib APIs the labs use
    needed = ["run", "create_task", "gather", "sleep", "timeout", "wait_for", "to_thread"]
    missing = [name for name in needed if not hasattr(asyncio, name)]
    if version[:2] < MIN and "timeout" not in missing:
        missing.append("timeout")  # what an older interpreter would lack
    if missing:
        print(f"FAIL  asyncio is missing: {', '.join(missing)}")
        if version[:2] < MIN:
            problems.append("These arrive with Python 3.11+; upgrading Python (above) fixes this.")
        else:
            problems.append(
                f"Your Python is new enough, so something is shadowing the stdlib: asyncio was "
                f"loaded from {getattr(asyncio, '__file__', '?')}. Rename any local file or folder "
                f"called asyncio(.py) and delete its __pycache__, then rerun."
            )
    else:
        print(f"PASS  asyncio has: {', '.join(needed)}")

    # 3. End-to-end smoke test: two 0.1 s sleeps run concurrently under a timeout
    if not problems:
        async def tick(n):
            await asyncio.sleep(0.1)
            return n

        async def smoke():
            async with asyncio.timeout(1):
                return await asyncio.gather(tick(1), tick(2))

        start = time.perf_counter()
        result = asyncio.run(smoke())
        elapsed = time.perf_counter() - start
        if result == [1, 2] and elapsed < 0.18:
            print(f"PASS  smoke test: gather -> {result} in {elapsed:.2f}s (concurrent)")
        else:
            print(f"FAIL  smoke test: got {result} in {elapsed:.2f}s, expected [1, 2] in ~0.10s")
            problems.append("Your machine may be heavily loaded; close other programs and retry.")

    if problems:
        print("\nHow to fix:")
        for p in problems:
            print(f"  - {p}")
        sys.exit(1)
    print("\nAll good. Start with ../01-coroutines/README.md")
    sys.exit(0)


if __name__ == "__main__":
    main()
