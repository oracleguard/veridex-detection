"""Pydantic schemas for API request/response validation"""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class RiskScore(BaseModel):
    """Individual risk score for a wallet/asset pair"""
    wallet: str
    asset_pair: str
    score: int = Field(..., ge=0, le=100, description="Risk score 0-100")
    benford_flag: bool = Field(default=False, description="Benford anomaly detected")
    ml_flag: bool = Field(default=False, description="ML classifier flagged")
    confidence: int = Field(..., ge=0, le=100, description="Confidence 0-100")
    timestamp: datetime


class ScoreBatchRequest(BaseModel):
    """Request for batch scoring"""
    wallets: List[str] = Field(..., min_items=1, max_items=1000)
    asset_pair: str = Field(..., min_length=3, max_length=28)


class ScoreBatchResponse(BaseModel):
    """Response with batch scores"""
    scores: List[RiskScore]
    total: int
    completed_at: datetime


class AlertResponse(BaseModel):
    """Fraud alert response"""
    wallet: str
    asset_pair: str
    score: int
    reason: str
    timestamp: datetime
    severity: str = Field(..., regex="^(low|medium|high|critical)$")


class WebhookSubscriber(BaseModel):
    """Webhook subscriber registration"""
    url: str = Field(..., regex="^https://")
    secret: str = Field(..., min_length=32)
    min_score: int = Field(default=70, ge=0, le=100)
    wallet_filter: Optional[List[str]] = None
    asset_pair_filter: Optional[str] = None


class ErrorResponse(BaseModel):
    """Standard error response"""
    error: str
    details: Optional[str] = None
    request_id: str
    timestamp: datetime
