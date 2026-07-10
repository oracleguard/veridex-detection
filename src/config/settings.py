"""Configuration and environment settings"""
from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from pathlib import Path

class Settings(BaseSettings):
    model_config = ConfigDict(env_file=".env", case_sensitive=True)
    
    LOG_LEVEL: str = "INFO"
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/veridex_detection"
    HORIZON_URL: str = "https://horizon-testnet.stellar.org"
    SOROBAN_RPC_URL: str = "https://soroban-testnet.stellar.org"
    NETWORK_PASSPHRASE: str = "Test SDF Network ; September 2015"
    LEDGERLENS_SCORE_CONTRACT_ID: str = ""
    LEDGERLENS_SERVICE_SECRET_KEY: str = ""
    LEDGERLENS_ADMIN_API_KEY: str = "dev_key"
    FEATURE_ARCHIVE_DIR: str = "./data/features"
    WEBHOOK_ENCRYPTION_KEY: str = ""

settings = Settings()
