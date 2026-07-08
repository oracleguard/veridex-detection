# ML Models

## Training

```python
from src.detection.ml_ensemble import FraudEnsemble
ensemble = FraudEnsemble()
ensemble.train(X_train, y_train)
```

## Inference

```python
scores = ensemble.predict(X_test)
```

## Model Serialization
- Save: model.save("path/to/model.pkl")
- Load: model.load("path/to/model.pkl")
