"""Check for Lab 03. Usage: python3 check.py [folder]   (default: this folder)"""
import asyncio
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import Checker, load_module, run_timed, show, target_folder  # noqa: E402
from fakes import FakeAsyncService  # noqa: E402

folder = target_folder(HERE)
m = load_module(folder, "fanout.py")
c = Checker("Lab 03: gather", folder)

# Slowest first, so completion order is the reverse of input order.
DELAYS = {"k1": 0.25, "k2": 0.15, "k3": 0.05}


def fetch_all_order():
    svc = FakeAsyncService(delays=DELAYS)
    got = asyncio.run(m.fetch_all(svc.fetch, ["k1", "k2", "k3"]))
    want = ["data:k1", "data:k2", "data:k3"]
    return list(got) == want if isinstance(got, (list, tuple)) else False, \
        f"{want} (input order, even though k3 finishes first)", show(got)


def fetch_all_concurrent():
    svc = FakeAsyncService(delays=DELAYS)
    _, elapsed = run_timed(m.fetch_all(svc.fetch, ["k1", "k2", "k3"]))
    return elapsed < 0.35, "~0.25 s (the slowest fetch), not 0.45 s (the sum)", f"{elapsed:.2f} s"


def fetch_all_many():
    svc = FakeAsyncService(default_delay=0.1)
    keys = [f"u{i}" for i in range(20)]
    got, elapsed = run_timed(m.fetch_all(svc.fetch, keys))
    in_order = isinstance(got, (list, tuple)) and list(got) == [f"data:{k}" for k in keys]
    ok = in_order and elapsed < 0.2
    got_s = (f"{len(got)} results, {'in' if in_order else 'NOT in'} input order, in {elapsed:.2f} s"
             if isinstance(got, (list, tuple)) else show(got))
    return ok, "20 results, in input order, in ~0.10 s", got_s


def fetch_all_empty():
    svc = FakeAsyncService()
    got = asyncio.run(m.fetch_all(svc.fetch, []))
    return got is not None and list(got) == [], "[]", show(got)


def safe_partial_failure():
    svc = FakeAsyncService(delays={"a": 0.05, "b": 0.1, "c": 0.15}, fail={"b"})
    want = {"ok": {"a": "data:a", "c": "data:c"}, "failed": {"b": "ValueError"}}
    try:
        got = asyncio.run(m.fetch_all_safe(svc.fetch, ["a", "b", "c"]))
    except NotImplementedError:
        raise
    except Exception as exc:
        return False, repr(want), f"raised {type(exc).__name__}: {exc}  <- the failure escaped and a/c were lost"
    return got == want, repr(want), show(got)


def safe_concurrent():
    svc = FakeAsyncService(delays={"a": 0.2, "b": 0.2, "c": 0.2}, fail={"a"})
    try:
        _, elapsed = run_timed(m.fetch_all_safe(svc.fetch, ["a", "b", "c"]))
    except NotImplementedError:
        raise
    except Exception as exc:
        return False, "~0.20 s and no exception", f"raised {type(exc).__name__}: {exc}"
    return elapsed < 0.3, "~0.20 s (still concurrent)", f"{elapsed:.2f} s"


c.case("fetch_all returns results in input order", fetch_all_order)
c.case("fetch_all runs fetches concurrently (timing)", fetch_all_concurrent)
c.case("fetch_all handles 20 keys concurrently", fetch_all_many)
c.case("fetch_all with no keys returns []", fetch_all_empty)
c.case("fetch_all_safe keeps successes when one fetch fails", safe_partial_failure)
c.case("fetch_all_safe is still concurrent", safe_concurrent)
c.finish()
