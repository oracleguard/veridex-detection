"""Horizon indexer worker for continuous trade ingestion"""
import asyncio
from src.config.settings import settings

async def run_indexer():
    """Continuously index trades from Horizon"""
    print(f"Starting indexer with Horizon URL: {settings.HORIZON_URL}")
    while True:
        try:
            # TODO: Stream trades from Horizon
            await asyncio.sleep(30)
        except Exception as e:
            print(f"Indexer error: {e}")
            await asyncio.sleep(60)

if __name__ == "__main__":
    asyncio.run(run_indexer())
