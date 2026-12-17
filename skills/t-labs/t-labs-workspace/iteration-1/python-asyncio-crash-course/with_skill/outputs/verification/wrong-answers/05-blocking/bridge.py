"""Plausible wrong answer for Lab 05: calls the sync function directly inside
`async def` (the classic Flask-habit bug). It returns the right values but
freezes the event loop while the blocking call runs."""
import asyncio


async def run_blocking(fn, *args):
    return fn(*args)  # blocks the loop


async def handle_request(user_id, db, fetch):
    user = db.get(f"user:{user_id}")         # blocks the loop for the whole DB call
    orders = await fetch(f"orders:{user_id}")
    return {"user": user, "orders": orders}
