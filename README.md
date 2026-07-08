# Veridex Detection Engine

Unified fraud detection system combining:
- **LedgerLens** wash trading detection (Benford's Law + ML)
- **Veridex** oracle integrity scoring (Graph analysis + Causal AI)

## Stack
- Python 3.10+
- FastAPI
- PostgreSQL
- scikit-learn, XGBoost, LightGBM
- Stellar SDK

## Quick Start

```bash
docker-compose up -d
python -m pytest tests/
curl http://localhost:8000/health
```

## API Endpoints

- `POST /v1/score-batch` - Batch scoring
- `GET /v1/scores/{wallet}` - Wallet risk score
- `GET /v1/markets/{pair}/risk` - Asset pair risk
- `GET /v1/alerts` - Recent fraud alerts

## Documentation

See [docs/](docs/) for full API reference and architecture.
