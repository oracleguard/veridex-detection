import asyncio

async def stream_trades():
    while True:
        yield {"trade": "data"}
        await asyncio.sleep(1)
