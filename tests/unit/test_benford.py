import pytest

def test_benford_detection():
    from src.detection.benford_engine import detect_benford_anomaly
    assert detect_benford_anomaly([100, 200, 300]) >= 0
