"""Soroban contract publisher for on-chain risk scores"""
from src.config.settings import settings

class SorobanPublisher:
    def __init__(self):
        self.contract_id = settings.LEDGERLENS_SCORE_CONTRACT_ID
        self.service_key = settings.LEDGERLENS_SERVICE_SECRET_KEY
    
    async def submit_score(self, wallet: str, asset_pair: str, score: int, confidence: int):
        """Submit risk score to Soroban contract"""
        # TODO: Call Soroban RPC to submit score
        print(f"Publishing score: {wallet} {asset_pair} {score}")

publisher = SorobanPublisher()
