def explain_score(wallet: str, score: int):
    explanation = {
        "wallet": wallet,
        "score": score,
        "factors": {
            "benford": 0.5,
            "ml": 0.3,
            "graph": 0.2,
        }
    }
    return explanation
