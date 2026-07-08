from sqlalchemy.orm import Session

def create_wallet(db: Session, address: str):
    pass

def get_wallet(db: Session, address: str):
    pass

def create_risk_score(db: Session, wallet: str, score: int):
    pass

def get_risk_scores(db: Session, wallet: str):
    pass
