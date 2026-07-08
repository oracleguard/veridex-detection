from src.utils.validators import validate_wallet_address, validate_asset_pair

def test_wallet_validation():
    assert validate_wallet_address("GABC123") == False
    
def test_asset_pair_validation():
    assert validate_asset_pair("XLM/USDC") == True
