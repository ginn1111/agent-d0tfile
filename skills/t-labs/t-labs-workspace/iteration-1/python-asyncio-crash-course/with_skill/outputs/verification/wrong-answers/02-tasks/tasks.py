"""Plausible wrong answer for Lab 02: awaits each task right after creating it
(so they run one after another), and drops the reference to the background task."""
import asyncio


async def fetch_two(fetch, a, b):
    result_a = await asyncio.create_task(fetch(a))  # waits here before b even starts
    result_b = await asyncio.create_task(fetch(b))
    return result_a, result_b


async def start_background(coro, registry):
    return asyncio.create_task(coro)  # never stored in registry
