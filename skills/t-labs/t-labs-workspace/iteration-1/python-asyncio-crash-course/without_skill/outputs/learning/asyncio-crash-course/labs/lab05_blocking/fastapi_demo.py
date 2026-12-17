"""Optional demo: the four ways to write a 1-second endpoint in FastAPI.

Run: uvicorn fastapi_demo:app --app-dir labs/lab05_blocking
Then hit each endpoint with 5 concurrent requests (see README) and compare timings.
"""

import asyncio
import time

from fastapi import FastAPI

app = FastAPI()


@app.get("/sync-blocking")
def sync_blocking():
    # Plain def -> FastAPI runs it in a threadpool, like a Flask view.
    # Blocking here only ties up one pool thread. Fine.
    time.sleep(1)
    return {"endpoint": "def + time.sleep", "ok": True}


@app.get("/async-nonblocking")
async def async_nonblocking():
    # async def -> runs on the event loop. asyncio.sleep yields. Fine, and cheapest.
    await asyncio.sleep(1)
    return {"endpoint": "async def + await asyncio.sleep", "ok": True}


@app.get("/async-blocking")
async def async_blocking():
    # async def -> runs on the event loop. time.sleep does NOT yield:
    # the whole worker is frozen for 1s, every other request waits. THE BUG.
    time.sleep(1)
    return {"endpoint": "async def + time.sleep", "ok": False}


@app.get("/async-to-thread")
async def async_to_thread():
    # async def, but the blocking call is pushed to a worker thread. Fine.
    await asyncio.to_thread(time.sleep, 1)
    return {"endpoint": "async def + to_thread(time.sleep)", "ok": True}
