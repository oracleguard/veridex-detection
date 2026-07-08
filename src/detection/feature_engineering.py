"""Feature engineering for ML models"""
from typing import Dict, List, Any
import numpy as np

def extract_features(trades: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Extract ML features from trade history"""
    features = {
        "trade_count": len(trades),
        "avg_amount": np.mean([t["amount"] for t in trades]) if trades else 0,
        "std_amount": np.std([t["amount"] for t in trades]) if trades else 0,
        "buy_ratio": sum(1 for t in trades if t.get("is_buy")) / len(trades) if trades else 0.5,
        "time_between_trades": 0,  # TODO: calculate
        "round_trip_frequency": 0,  # TODO: calculate
    }
    return features
