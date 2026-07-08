import numpy as np

def extract_temporal_features(trades):
    intervals = np.diff([t['timestamp'] for t in trades])
    return {
        'mean_interval': np.mean(intervals),
        'std_interval': np.std(intervals),
    }

def extract_statistical_features(amounts):
    return {
        'mean': np.mean(amounts),
        'std': np.std(amounts),
        'skew': 0.0,  # TODO: calculate
    }
