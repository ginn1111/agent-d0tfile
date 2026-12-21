"""Check for Lab 05. Usage: python3 check.py [folder]   (default: this folder)"""
import asyncio
import sys
import threading
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "_shared"))
from checklib import Checker, load_module, run_timed, show, target_folder  # noqa: E402
from fakes import FakeAsyncService, FakeBlockingClient, Heartbeat  # noqa: E402

folder = target_folder(HERE)
m = load_module(folder, "bridge.py")
c = Checker("Lab 05: blocking code", folder)


def run_blocking_value():
    def add(a, b):
        time.sleep(0.05)
        return a + b

    got = asyncio.run(m.run_blocking(add, 2, 3))
    return got == 5, "5 (add(2, 3) passed through *args)", show(got)


def run_blocking_other_thread():
    seen = {}

    def where():
        seen["thread"] = threading.current_thread() is threading.main_thread()
        return "ok"

    asyncio.run(m.run_blocking(where))
    on_main = seen.get("thread")
    return on_main is False, "fn runs in a worker thread, not the event loop's thread", \
        "ran on the event loop's (main) thread" if on_main else f"thread info: {seen!r}"


def run_blocking_loop_free():
    db = FakeBlockingClient(delay=0.2)
    hb = Heartbeat(interval=0.02)

    async def scenario():
        beat = asyncio.create_task(hb.run(0.2))  # heartbeat starts its 0.2 s window first
        await asyncio.sleep(0)
        await m.run_blocking(db.get, "k")
        await beat

    asyncio.run(scenario())
    return hb.ticks >= 5, ">= 5 heartbeat ticks during a 0.2 s blocking call (loop stays free)", \
        f"{hb.ticks} ticks"


def handle_request_value():
    db = FakeBlockingClient(delay=0.05)
    svc = FakeAsyncService(default_delay=0.05)
    got = asyncio.run(m.handle_request(7, db, svc.fetch))
    want = {"user": "row:user:7", "orders": "data:orders:7"}
    return got == want, repr(want), show(got)


def handle_request_concurrent():
    db = FakeBlockingClient(delay=0.2)
    svc = FakeAsyncService(default_delay=0.2)
    hb = Heartbeat(interval=0.02)

    async def scenario():
        beat = asyncio.create_task(hb.run(0.2))  # heartbeat starts its 0.2 s window first
        await asyncio.sleep(0)
        start = time.perf_counter()
        await m.handle_request(7, db, svc.fetch)
        elapsed = time.perf_counter() - start
        await beat
        return elapsed

    elapsed = asyncio.run(scenario())
    ok = elapsed < 0.3 and hb.ticks >= 5
    return ok, "~0.20 s total and >= 5 heartbeat ticks", f"{elapsed:.2f} s, {hb.ticks} ticks"


c.case("run_blocking returns fn's result", run_blocking_value)
c.case("run_blocking runs fn off the event loop thread", run_blocking_other_thread)
c.case("event loop keeps ticking during run_blocking", run_blocking_loop_free)
c.case("handle_request returns user and orders", handle_request_value)
c.case("handle_request overlaps the sync and async calls without blocking", handle_request_concurrent)
c.finish()
