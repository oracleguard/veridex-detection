"""Database models for fraud detection storage"""
from sqlalchemy import Column, String, Integer, Float, DateTime, Boolean, UUID, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()


class Wallet(Base):
    """Unique wallets being tracked"""
    __tablename__ = "wallets"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    address = Column(String(56), unique=True, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_scored_at = Column(DateTime, nullable=True)


class RiskScoreRecord(Base):
    """Risk scores by wallet/asset pair"""
    __tablename__ = "risk_scores"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    wallet_id = Column(UUID(as_uuid=True), ForeignKey("wallets.id"), nullable=False, index=True)
    asset_pair = Column(String(28), nullable=False, index=True)  # e.g., "XLM/USDC"
    score = Column(Integer, nullable=False)  # 0-100
    benford_flag = Column(Boolean, default=False)
    ml_flag = Column(Boolean, default=False)
    confidence = Column(Integer, nullable=False)  # 0-100
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    ledger_sequence = Column(Integer, nullable=True)


class TradeRecord(Base):
    """Historical trades from Horizon"""
    __tablename__ = "trades"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    wallet_id = Column(UUID(as_uuid=True), ForeignKey("wallets.id"), nullable=False, index=True)
    asset_pair = Column(String(28), nullable=False, index=True)
    amount = Column(Float, nullable=False)
    price = Column(Float, nullable=True)
    is_buy = Column(Boolean, nullable=False)
    ledger_sequence = Column(Integer, nullable=False, unique=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)


class OnChainSubmission(Base):
    """Audit trail of Soroban contract submissions"""
    __tablename__ = "on_chain_submissions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    wallet_id = Column(UUID(as_uuid=True), ForeignKey("wallets.id"), nullable=False)
    asset_pair = Column(String(28), nullable=False)
    score = Column(Integer, nullable=False)
    confidence = Column(Integer, nullable=False)
    tx_hash = Column(String(64), nullable=True, unique=True)
    status = Column(String(32), default="pending")  # pending, submitted, confirmed, failed
    error_message = Column(String(500), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)


class WebhookSubscription(Base):
    """Webhook alert subscribers"""
    __tablename__ = "webhook_subscriptions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    url = Column(String(500), nullable=False)
    secret_hash = Column(String(64), nullable=False)  # SHA256(secret)
    min_score = Column(Integer, default=70)
    wallet_filter = Column(String(500), nullable=True)  # JSON array
    asset_pair_filter = Column(String(100), nullable=True)
    status = Column(String(32), default="active")  # active, inactive, failed
    failed_deliveries = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_delivered_at = Column(DateTime, nullable=True)


class ModelRetrainRun(Base):
    """Model retraining execution history"""
    __tablename__ = "model_retrain_runs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    model_name = Column(String(100), nullable=False)  # random_forest, xgboost, lightgbm
    old_version = Column(String(50), nullable=True)
    new_version = Column(String(50), nullable=False)
    auc_roc_old = Column(Float, nullable=True)
    auc_roc_new = Column(Float, nullable=False)
    promoted = Column(Boolean, default=False)
    drift_detected = Column(Boolean, default=False)
    psi_threshold = Column(Float, default=0.25)
    reason = Column(String(500), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
