"""Lab 03 reference solution."""
import asyncio


async def fetch_all(fetch, keys):
    return await asyncio.gather(*(fetch(k) for k in keys))


async def fetch_all_safe(fetch, keys):
    results = await asyncio.gather(*(fetch(k) for k in keys), return_exceptions=True)
    out = {"ok": {}, "failed": {}}
    for key, result in zip(keys, results):  # gather keeps input order, so zip lines up
        if isinstance(result, Exception):
            out["failed"][key] = type(result).__name__
        else:
            out["ok"][key] = result
    return out
