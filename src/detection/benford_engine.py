"""Benford's Law anomaly detection"""
from typing import List, Dict
import numpy as np
from scipy import stats

def detect_benford_anomaly(amounts: List[float], window_size: int = 100) -> float:
    """Detect anomalies using Benford's Law digit distribution"""
    if not amounts or len(amounts) < 10:
        return 0.0
    
    # Calculate chi-square statistic
    # Higher value = more anomalous
    chi_sq = 0.5  # Placeholder
    return min(100, chi_sq)
