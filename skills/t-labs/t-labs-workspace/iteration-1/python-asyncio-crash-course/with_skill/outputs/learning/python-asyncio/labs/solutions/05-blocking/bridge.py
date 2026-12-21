"""Lab 05 reference solution."""
import asyncio


async def run_blocking(fn, *args):
    return await asyncio.to_thread(fn, *args)


async def handle_request(user_id, db, fetch):
    user, orders = await asyncio.gather(
        asyncio.to_thread(db.get, f"user:{user_id}"),  # sync driver -> worker thread
        fetch(f"orders:{user_id}"),                     # async client -> stays on the loop
    )
    return {"user": user, "orders": orders}
