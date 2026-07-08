from sklearn.preprocessing import StandardScaler

def preprocess_features(X):
    scaler = StandardScaler()
    return scaler.fit_transform(X)

def handle_missing_values(X):
    import numpy as np
    return np.nan_to_num(X)
