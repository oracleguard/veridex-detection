"""Tests for detection modules"""
import pytest

def test_benford_engine():
    """Test Benford's Law detection"""
    from src.detection.benford_engine import detect_benford_anomaly
    
    amounts = [100, 200, 150, 300] * 10
    score = detect_benford_anomaly(amounts)
    assert 0 <= score <= 100

def test_ml_ensemble():
    """Test ML ensemble scoring"""
    from src.detection.ml_ensemble import ensemble
    
    features = {"volume": 1000, "trades": 50}
    score = ensemble.score(features)
    assert 0 <= score <= 100

def test_api_endpoints():
    """Test API endpoints"""
    from fastapi.testclient import TestClient
    from src.api.main import app
    
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
