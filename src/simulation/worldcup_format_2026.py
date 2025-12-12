
import pandas as pd
import random
from typing import List, Dict

# World Cup 2026 Format
# 48 Teams
# 12 Groups of 4 (A to L)
# Top 2 + 8 Best 3rd place advance to Round of 32

GROUPS = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L']

def create_groups(teams: List[Dict[str, any]]) -> Dict[str, List[Dict]]:
    """
    Distribute 48 teams into 12 groups.
    teams: List of dicts with 'team', 'elo', etc.
    Assumption: teams is sorted by seeding or randomized already.
    Returns: Dict { 'A': [team1, team2...], ... }
    """
    num_groups = 12
    groups = {g: [] for g in GROUPS}
    
    # Simple snake draft or just sequential fill for now
    # Ideally use pots logic if we had pots
    for i, team in enumerate(teams):
        group_idx = i % num_groups
        group_name = GROUPS[group_idx]
        groups[group_name].append(team)
        
    return groups

def calculate_group_standings(group_matches: List[Dict]) -> pd.DataFrame:
    """
    Calculate standings for a group based on match results.
    matches: List of {'home', 'away', 'home_score', 'away_score'}
    Returns DataFrame with Points, GD, GF.
    """
    # Assume we process one group's matches
    # Extract unique teams
    teams = set([m['home'] for m in group_matches] + [m['away'] for m in group_matches])
    standings = {t: {'Points': 0, 'GD': 0, 'GF': 0, 'GP': 0} for t in teams}
    
    for m in group_matches:
        h = m['home']
        a = m['away']
        hs = m['home_score']
        as_ = m['away_score']
        
        standings[h]['GP'] += 1
        standings[a]['GP'] += 1
        standings[h]['GF'] += hs
        standings[a]['GF'] += as_
        standings[h]['GD'] += (hs - as_)
        standings[a]['GD'] += (as_ - hs)
        
        if hs > as_:
            standings[h]['Points'] += 3
        elif as_ > hs:
            standings[a]['Points'] += 3
        else:
            standings[h]['Points'] += 1
            standings[a]['Points'] += 1
            
    df = pd.DataFrame.from_dict(standings, orient='index')
    # Sort: Points, GD, GF
    df = df.sort_values(by=['Points', 'GD', 'GF'], ascending=False)
    return df

def determine_knockout_qualifiers(all_group_standings: Dict[str, pd.DataFrame]) -> List[str]:
    """
    Determine the 32 teams qualifying for the knockout stage.
    Top 2 from each group (24 teams) + 8 best 3rd place teams.
    """
    qualifiers = []
    third_place_teams = []
    
    for group_name, df in all_group_standings.items():
        # Top 2
        top2 = df.index[:2].tolist()
        qualifiers.extend(top2)
        
        # 3rd place
        if len(df) >= 3:
            t3 = df.index[2]
            stats = df.iloc[2].to_dict()
            stats['team'] = t3
            stats['group'] = group_name
            third_place_teams.append(stats)
            
    # Rank 3rd place teams
    df_3rd = pd.DataFrame(third_place_teams)
    if not df_3rd.empty:
        df_3rd = df_3rd.sort_values(by=['Points', 'GD', 'GF'], ascending=False)
        best_8_3rd = df_3rd.head(8)['team'].tolist()
        qualifiers.extend(best_8_3rd)
        
    return qualifiers

def generate_bracket_pairings(qualifiers: List[str]) -> List[Tuple[str, str]]:
    """
    Generate Round of 32 pairings.
    Simplification: Random pairing or standard bracket if we had a fixed logic.
    For this demo, we'll just pair them sequentially or randomly.
    """
    # TODO: Implement proper 2026 bracket logic (which is complex and depends on which 3rd places qualify)
    # For now: Random Pairings of the 32 teams
    q_copy = qualifiers.copy()
    # random.shuffle(q_copy) # Maybe don't shuffle to keep deterministic if input is deterministic
    
    pairings = []
    for i in range(0, len(q_copy), 2):
        if i+1 < len(q_copy):
            pairings.append((q_copy[i], q_copy[i+1]))
            
    return pairings
