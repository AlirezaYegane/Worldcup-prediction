
import pytest
from src.simulation.worldcup_format_2026 import create_groups, calculate_group_standings

def test_create_groups():
    teams = [{'team': f"Team{i}"} for i in range(48)]
    groups = create_groups(teams)
    
    assert len(groups) == 12
    assert len(groups['A']) == 4
    # Check total teams
    total = sum([len(g) for g in groups.values()])
    assert total == 48

def test_calculate_group_standings():
    matches = [
        {'home': 'A', 'away': 'B', 'home_score': 2, 'away_score': 1}, # A wins
        {'home': 'C', 'away': 'D', 'home_score': 0, 'away_score': 0}, # Draw
        {'home': 'A', 'away': 'C', 'home_score': 1, 'away_score': 0}, # A wins
    ]
    
    df = calculate_group_standings(matches)
    
    # A: 2 Wins -> 6 Points
    assert df.loc['A', 'Points'] == 6
    # B: 0 Points
    assert df.loc['B', 'Points'] == 0
    # C: 1 Draw, 1 Loss -> 1 Point
    assert df.loc['C', 'Points'] == 1
    # D: 1 Draw -> 1 Point
    assert df.loc['D', 'Points'] == 1
