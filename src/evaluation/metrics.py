
import numpy as np

def ranked_probability_score(probs, outcome):
    """
    Calculate Ranked Probability Score (RPS) for a single match.
    
    Args:
        probs: Array/List of size 3 [prob_loss, prob_draw, prob_win] or similar.
               Strictly: [prob_away_win, prob_draw, prob_home_win] IF outcome is coded:
               0: Away Win
               1: Draw
               2: Home Win
               But standard RPS is for ordinal outcomes (Team A goals < Team B goals, Draw, Team A > Team B).
               Let's assume input probs are [prob_away_win, prob_draw, prob_home_win] (Outcomes 0, 1, 2)
               Wait, usually people do Home Win, Draw, Away Win (H, D, A).
               Let's standardize: [prob_H, prob_D, prob_A] 
               Outcomes: 0 -> H, 1 -> D, 2 -> A (ordinal?)
               Actually "Home Win" > "Draw" > "Away Win" is one ordering, or Goals Home > Goals Away.
               The standard RPS considers cumulative distribution.
               Let's assume classes are ordered: Away Win, Draw, Home Win (by goal difference).
               So index 0: Away Win, 1: Draw, 2: Home Win.
        outcome: The actual outcome index (0=Away, 1=Draw, 2=Home).
        
    Returns:
        float: RPS value (0 to 1, lower is better).
    """
    # Probs: [P(AwayWin), P(Draw), P(HomeWin)]
    # Cumulative: [P(Away), P(Away)+P(Draw), 1.0]
    
    # Let's align with input [prob_home, prob_draw, prob_away] from model
    # Order: Home Win, Draw, Away Win.
    # THIS IS NOT STRICTLY ORDINAL in a single dimension unless we view it as Goal Diff.
    # Goal Diff: >0, 0, <0.
    # So Order: Home Win, Draw, Away Win is fine.
    
    # probs = [P(Home), P(Draw), P(Away)]
    # outcome 0 => Home, 1 => Draw, 2 => Away
    
    cum_probs = np.cumsum(probs)
    
    cum_outcome = np.zeros_like(cum_probs)
    # If outcome is k, then for r < k, cum_outcome[r] = 0, for r >= k, cum_outcome[r] = 1
    # But usually outcome is one-hot vector [e1, e2, e3], then cum_outcome is cumsum.
    if outcome == 0: # Home Win
        vec = [1, 0, 0]
    elif outcome == 1: # Draw
        vec = [0, 1, 0]
    else: # Away Win
        vec = [0, 0, 1]
    
    cum_actual = np.cumsum(vec)
    
    # RPS = (1/(r-1)) * sum((cum_prob - cum_actual)**2)
    # r = 3 outcomes. 1/(3-1) = 0.5
    rps = 0.5 * np.sum((cum_probs - cum_actual)**2)
    return rps

def accuracy(probs, outcome):
    """
    Args:
        probs: [prob_outcome_0, ... prob_outcome_k]
        outcome: Actual outcome index
    """
    predicted = np.argmax(probs)
    return 1.0 if predicted == outcome else 0.0
