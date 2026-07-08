def validate_wallet_address(addr: str) -> bool:
    return addr.startswith("G") and len(addr) == 56

def validate_asset_pair(pair: str) -> bool:
    parts = pair.split("/")
    return len(parts) == 2
