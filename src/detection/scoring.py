def combine_scores(benford: float, ml: float, graph: float) -> int:
    weights = {"benford": 0.3, "ml": 0.5, "graph": 0.2}
    combined = (benford * weights["benford"] +
                ml * weights["ml"] +
                graph * weights["graph"])
    return int(combined * 100)

def clamp_score(score: int) -> int:
    return max(0, min(100, score))
