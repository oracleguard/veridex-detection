class MetricsCollector:
    def __init__(self):
        self.benford_scores = []
        self.ml_scores = []
    
    def add_score(self, score_type: str, value: float):
        pass
    
    def get_summary(self):
        return {}
