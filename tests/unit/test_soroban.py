def test_soroban_client():
    from src.soroban.client import SorobanClient
    client = SorobanClient("http://localhost:8000")
    assert client is not None
