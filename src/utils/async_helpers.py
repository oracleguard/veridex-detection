import asyncio

async def run_in_parallel(*tasks):
    return await asyncio.gather(*tasks)

async def run_with_timeout(coro, timeout: int):
    return await asyncio.wait_for(coro, timeout)
