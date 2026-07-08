class EnsembleModel:
    def __init__(self):
        self.models = {}
    
    def train(self, X, y):
        pass
    
    def predict(self, X):
        return [0.5] * len(X)
