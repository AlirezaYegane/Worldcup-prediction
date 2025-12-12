
import pandas as pd
import numpy as np
import statsmodels.api as sm
import statsmodels.formula.api as smf
from typing import Tuple

class PoissonModel:
    def __init__(self):
        self.home_model = None
        self.away_model = None
        
    def fit(self, X: pd.DataFrame, y_home: pd.Series, y_away: pd.Series):
        """
        Fit the Poisson model.
        
        Args:
            X: Features DataFrame. tailored for what the model expects.
               We expect at least 'home_elo', 'away_elo'.
               If we want to use team-names (Double Poisson), we would need categorical columns.
               For this implementation, we'll assume an ELO-based approach for simplicity and generalization to 2026 teams.
            y_home: Series of home goals.
            y_away: Series of away goals.
        """
        # Combine X and y for statsmodels formula API
        data_home = X.copy()
        data_home['goals'] = y_home
        
        data_away = X.copy()
        data_away['goals'] = y_away
        
        # Simple ELO based formula
        # Home Goals ~ HomeElo + AwayElo + Neutral(opt)
        # We can add 'neutral' flag if available in X
        
        formula = 'goals ~ home_elo + away_elo'
        if 'neutral' in X.columns:
            formula += ' + neutral'
            
        # Fit Home Goals Model
        self.home_model = smf.glm(formula=formula, data=data_home, 
                                  family=sm.families.Poisson()).fit()
        
        # Fit Away Goals Model
        self.away_model = smf.glm(formula=formula, data=data_away, 
                                  family=sm.families.Poisson()).fit()
                                  
    def predict(self, X: pd.DataFrame) -> Tuple[pd.Series, pd.Series]:
        """
        Predict expected goals for home and away teams.
        
        Args:
            X: Features DataFrame.
            
        Returns:
            (avg_home_goals, avg_away_goals)
        """
        lambdas_home = self.home_model.predict(X)
        lambdas_away = self.away_model.predict(X)
        
        return lambdas_home, lambdas_away
    
    def predict_proba(self, X: pd.DataFrame, max_goals: int = 10) -> pd.DataFrame:
        """
        Predict probabilities of Home Win, Draw, Away Win.
        
        Args:
            X: Features DataFrame.
            max_goals: Maximum goals to consider for summation.
            
        Returns:
            DataFrame with columns ['prob_home', 'prob_draw', 'prob_away']
        """
        from scipy.stats import poisson
        
        lambdas_home, lambdas_away = self.predict(X)
        
        probs_home = []
        probs_draw = []
        probs_away = []
        
        for lh, la in zip(lambdas_home, lambdas_away):
            # Probability matrix of scores
            pmf_home = poisson.pmf(np.arange(max_goals + 1), lh)
            pmf_away = poisson.pmf(np.arange(max_goals + 1), la)
            
            # Outer product to get joint prob matrix (assuming independence)
            match_probs = np.outer(pmf_home, pmf_away)
            
            # Sum for outcomes
            # Home Win: tril (lower triangle) where i > j
            p_home = np.tril(match_probs, -1).sum()
            
            # Draw: diagonal
            p_draw = np.trace(match_probs)
            
            # Away Win: triu (upper triangle) where j > i
            p_away = np.triu(match_probs, 1).sum()
            
            probs_home.append(p_home)
            probs_draw.append(p_draw)
            probs_away.append(p_away)
            
        return pd.DataFrame({
            'prob_home': probs_home,
            'prob_draw': probs_draw,
            'prob_away': probs_away
        })
