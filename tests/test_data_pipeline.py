
import pytest
import pandas as pd
from unittest.mock import patch, MagicMock
from src.data_pipeline.load_ratings import calculate_elo_ratings

def test_calculate_elo_ratings():
    # Setup mock data
    data = {
        'date': pd.to_datetime(['2020-01-01', '2020-01-05']),
        'home_team': ['TeamA', 'TeamA'],
        'away_team': ['TeamB', 'TeamC'],
        'home_score': [2, 1],
        'away_score': [1, 1],
        'neutral': [False, False] # Optional if logic changes
    }
    df = pd.DataFrame(data)
    
    ratings, history = calculate_elo_ratings(df, start_rating=1000, k_factor=20)
    
    # TeamA beat TeamB. TeamA should gain, TeamB should lose.
    assert ratings['TeamA'] > 1000
    assert ratings['TeamB'] < 1000
    
    # Second match TeamA draw TeamC.
    # TeamA (stronger now) draw TeamC (1000). TeamA should lose points, TeamC should gain.
    # Wait, 1000 vs 1000. TeamA > 1000. Expected A > 0.5. Actual 0.5. Change < 0.
    
    assert ratings['TeamC'] > 1000 # Since they drew against a stronger team (TeamA > 1000)
    # Actually, TeamA ELO after match 1 is > 1000.
    # Match 2: Home TeamA (Rating > 1000) vs Away TeamC (Rating 1000).
    # Expected Home Win prob > 0.5.
    # Result Draw (0.5).
    # TeamA change: K * (0.5 - >0.5) < 0. So TeamA decreases.
    # TeamC change: K * (0.5 - <0.5) > 0. So TeamC increases.
    assert ratings['TeamC'] > 1000
