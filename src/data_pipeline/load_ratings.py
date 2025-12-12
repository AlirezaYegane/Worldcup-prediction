
import pandas as pd
import numpy as np
from src.data_pipeline.load_results import load_results

def calculate_elo_ratings(df_results: pd.DataFrame, k_factor: int = 20, start_rating: float = 1500.0) -> dict:
    """
    Calculate ELO ratings for all teams based on match history.
    
    Args:
        df_results: DataFrame with columns ['date', 'home_team', 'away_team', 'home_score', 'away_score']
        k_factor: ELO K-factor (sensitivity to recent results).
        start_rating: Initial rating for new teams.
        
    Returns:
        dict: Mapping of team name to current ELO rating.
    """
    # Sort by date
    df = df_results.sort_values('date').reset_index(drop=True)
    
    ratings = {}
    
    def get_rating(team):
        return ratings.get(team, start_rating)
    
    def update_rating(team, change):
        ratings[team] = get_rating(team) + change
        
    history = []

    for _, row in df.iterrows():
        home_team = row['home_team']
        away_team = row['away_team']
        
        home_score = row['home_score']
        away_score = row['away_score']
        
        # Determine outcome
        if home_score > away_score:
            actual_home = 1.0
            actual_away = 0.0
        elif home_score < away_score:
            actual_home = 0.0
            actual_away = 1.0
        else: # Draw
            actual_home = 0.5
            actual_away = 0.5
            
        r_home = get_rating(home_team)
        r_away = get_rating(away_team)
        
        # Expected scores
        # E_a = 1 / (1 + 10 ^ ((R_b - R_a) / 400))
        expected_home = 1 / (1 + 10 ** ((r_away - r_home) / 400))
        expected_away = 1 / (1 + 10 ** ((r_home - r_away) / 400))
        
        # Calculate new ratings
        # R' = R + K * (S - E)
        change_home = k_factor * (actual_home - expected_home)
        change_away = k_factor * (actual_away - expected_away)
        
        update_rating(home_team, change_home)
        update_rating(away_team, change_away)
        
        history.append({
            'date': row['date'],
            'home_team': home_team,
            'away_team': away_team,
            'home_rating_before': r_home,
            'away_rating_before': r_away,
            'home_rating_after': ratings[home_team],
            'away_rating_after': ratings[away_team]
        })
        
    return ratings, pd.DataFrame(history)

def get_current_ratings() -> pd.DataFrame:
    """Load results and return current ratings as a DataFrame."""
    df = load_results()
    final_ratings, _ = calculate_elo_ratings(df)
    
    rating_df = pd.DataFrame(list(final_ratings.items()), columns=['team', 'rating'])
    rating_df = rating_df.sort_values('rating', ascending=False).reset_index(drop=True)
    
    return rating_df
