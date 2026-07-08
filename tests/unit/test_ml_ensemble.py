def test_ensemble_scoring():
    from src.detection.ml_ensemble import FraudEnsemble
    ensemble = FraudEnsemble()
    assert 0 <= ensemble.score({}) <= 100
