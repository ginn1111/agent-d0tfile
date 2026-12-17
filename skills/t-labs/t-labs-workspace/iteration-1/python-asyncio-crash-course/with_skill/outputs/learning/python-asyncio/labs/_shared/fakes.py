"""Fake services the checks pass into your functions.

They stand in for "a slow HTTP call" or "a database query" without any
network: every delay is a fixed number of seconds, so runs are repeatable.
Each fake records what happened (started, finished, cancelled) so the check
can tell *how* your code behaved, not just what it returned.
"""
import asyncio
import time


class FakeAsyncService:
    """An async 'HTTP client'. `await svc.fetch(key)` -> "data:<key>".

    delays: seconds to sleep per key (default `default_delay`)
    fail:   keys that raise ValueError after their delay
    """

    def __init__(self, delays=None, default_delay=0.2, fail=()):
        self.delays = dict(delays or {})
        self.default_delay = default_delay
        self.fail = set(fail)
        self.started = []
        self.finished = []
        self.cancelled = []

    async def fetch(self, key):
        self.started.append(key)
        try:
            await asyncio.sleep(self.delays.get(key, self.default_delay))
        except asyncio.CancelledError:
            self.cancelled.append(key)
            raise
        if key in self.fail:
            self.finished.append(key)
            raise ValueError(f"backend error for {key!r}")
        self.finished.append(key)
        return f"data:{key}"


class FakeBlockingClient:
    """A *sync* 'legacy DB driver' like the ones you call from Flask.

    `client.get(key)` blocks the calling thread with time.sleep(delay).
    """

    def __init__(self, delay=0.2):
        self.delay = delay
        self.calls = []

    def get(self, key):
        self.calls.append(key)
        time.sleep(self.delay)
        return f"row:{key}"


class Heartbeat:
    """Ticks every `interval` seconds while the event loop is free.

    If someone blocks the loop (time.sleep, a sync DB call), ticks stop.
    """

    def __init__(self, interval=0.02):
        self.interval = interval
        self.ticks = 0

    async def run(self, seconds):
        end = time.perf_counter() + seconds
        while time.perf_counter() < end:
            await asyncio.sleep(self.interval)
            self.ticks += 1
