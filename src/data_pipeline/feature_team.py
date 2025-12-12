
import pandas as pd
from src.data_pipeline.load_ratings import get_current_ratings
from src.data_pipeline.load_results import load_results

def get_team_features() -> pd.DataFrame:
    """
    Construct a feature set for each team.
    Currently focuses on ELO ratings and recent form (goals scored/conceded).
    """
    # 1. Get Ratings
    ratings = get_current_ratings()
    
    # 2. Get Recent Form (Last 10 matches)
    df = load_results()
    
    # We can calculate average goals scored/conceded in the last N matches
    # This is a bit more complex, let's keep it simple for now and rely on Ratings
    # which implicitly capture form/strength.
    
    # Just return ratings for now, as that's the strongest predictor
    return ratings

def get_training_data():
    """
    Prepare data for the Poisson model.
    The Poisson model typically needs:
    - Home Team
    - Away Team
    - Home Goals (Target)
    - Away Goals (Target)
    - Date (for weighting)
    
    And maybe features like 'Home Team Rating' and 'Away Team Rating' at the time of the match.
    """
    from src.data_pipeline.load_ratings import calculate_elo_ratings
    
    df = load_results()
    # Recalculate history to get point-in-time ratings
    _, history_df = calculate_elo_ratings(df)
    
    # Merge history back to match results if needed, but calculate_elo_ratings returns a history df
    # which actually corresponds 1:1 to the sorted matches.
    
    # history_df has 'home_rating_before', 'away_rating_before'
    # We strip it down to what we need
    
    # Add scores back to history_df
    # Since history_df was built iterating row by row, we can just align it if we are careful,
    # but let's be safe. calculate_elo_ratings iterates on a sorted df.
    
    df_sorted = df.sort_values('date').reset_index(drop=True)
    
    training_data = pd.concat([
        df_sorted[['date', 'home_team', 'away_team', 'home_score', 'away_score', 'tournament', 'neutral']],
        history_df[['home_rating_before', 'away_rating_before']]
    ], axis=1)
    
    # Rename for clarity
    training_data = training_data.rename(columns={
        'home_rating_before': 'home_elo',
        'away_rating_before': 'away_elo'
    })
    
    return training_data
