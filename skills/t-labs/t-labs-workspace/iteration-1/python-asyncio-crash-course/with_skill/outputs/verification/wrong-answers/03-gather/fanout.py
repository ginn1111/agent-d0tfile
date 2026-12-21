"""Plausible wrong answer for Lab 03: collects results in completion order
(as_completed) instead of input order, and uses plain gather() for the "safe"
version, so the first exception throws away every other result."""
import asyncio


async def fetch_all(fetch, keys):
    results = []
    for fut in asyncio.as_completed([fetch(k) for k in keys]):
        results.append(await fut)  # completion order, not input order
    return results


async def fetch_all_safe(fetch, keys):
    results = await asyncio.gather(*(fetch(k) for k in keys))  # raises on first failure
    return {"ok": dict(zip(keys, results)), "failed": {}}
