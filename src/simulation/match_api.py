
import numpy as np
import pandas as pd
from typing import Tuple

def simulate_match(model, home_team: str, away_team: str, home_elo: float, away_elo: float, neutral: bool = True) -> Tuple[int, int]:
    """
    Simulate a single match result using the provided Poisson model.
    """
    # Create feature DataFrame for prediction
    # Assuming model expects 'home_elo', 'away_elo', 'neutral' columns
    X = pd.DataFrame({
        'home_elo': [home_elo],
        'away_elo': [away_elo],
        'neutral': [1 if neutral else 0]
    })
    
    # Predict expected lambdas
    lambda_home, lambda_away = model.predict(X)
    lambda_home = lambda_home.iloc[0]
    lambda_away = lambda_away.iloc[0]
    
    # Sample from Poisson
    home_score = np.random.poisson(lambda_home)
    away_score = np.random.poisson(lambda_away)
    
    return home_score, away_score

def simulate_match_outcome_probs(model, home_elo: float, away_elo: float, neutral: bool = True) -> dict:
    """
    Get win/draw/loss probabilities for a match.
    """
    X = pd.DataFrame({
        'home_elo': [home_elo],
        'away_elo': [away_elo],
        'neutral': [1 if neutral else 0]
    })
    
    probs_df = model.predict_proba(X)
    return probs_df.iloc[0].to_dict()
