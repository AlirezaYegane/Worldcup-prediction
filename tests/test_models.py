
import pytest
import pandas as pd
import numpy as np
from src.models.base_poisson import PoissonModel

def test_poisson_model_fit_predict():
    # Mock data
    X = pd.DataFrame({
        'home_elo': [1500, 1600, 1400],
        'away_elo': [1400, 1500, 1600],
        'neutral': [0, 0, 1]
    })
    y_home = pd.Series([2, 1, 0])
    y_away = pd.Series([0, 1, 2])
    
    model = PoissonModel()
    model.fit(X, y_home, y_away)
    
    assert model.home_model is not None
    assert model.away_model is not None
    
    lambdas_h, lambdas_a = model.predict(X)
    assert len(lambdas_h) == 3
    assert len(lambdas_a) == 3
    assert (lambdas_h >= 0).all()
    
    probs = model.predict_proba(X.iloc[0:1])
    assert 'prob_home' in probs.columns
    assert np.isclose(probs.sum(axis=1).iloc[0], 1.0, atol=0.01)
