from functools import lru_cache

@lru_cache(maxsize=1024)
def get_cached_score(wallet: str, asset_pair: str):
    return None
