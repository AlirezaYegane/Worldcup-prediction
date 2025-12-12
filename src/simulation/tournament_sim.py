
import pandas as pd
from typing import List, Dict, Tuple
from src.simulation.worldcup_format_2026 import create_groups, calculate_group_standings, determine_knockout_qualifiers, generate_bracket_pairings, GROUPS
from src.simulation.match_api import simulate_match

class WorldCupSimulation:
    def __init__(self, teams: List[Dict], model, features_df: pd.DataFrame = None):
        """
        teams: List of dicts [{'team': 'Name', 'elo': 1234}, ...]
        model: Trained PoissonModel
        """
        self.teams = teams
        self.model = model
        self.team_map = {t['team']: t for t in teams}
        
    def simulate_tournament(self) -> Dict:
        """
        Run one full tournament simulation.
        Returns: Dict with results (winner, matches, etc.)
        """
        # 1. Group Stage
        groups = create_groups(self.teams)
        group_results = {}
        all_matches = []
        
        for g_name, g_teams in groups.items():
            matches = []
            # Round Robin in group (4 teams -> 6 matches)
            for i in range(len(g_teams)):
                for j in range(i+1, len(g_teams)):
                    t1 = g_teams[i]
                    t2 = g_teams[j]
                    
                    hs, as_ = simulate_match(self.model, t1['team'], t2['team'], t1['elo'], t2['elo'])
                    
                    matches.append({
                        'group': g_name,
                        'home': t1['team'],
                        'away': t2['team'],
                        'home_score': hs,
                        'away_score': as_
                    })
                    all_matches.append(matches[-1])
            
            group_standings = calculate_group_standings(matches)
            group_results[g_name] = group_standings
            
        # 2. Knockout Qualification
        qualifiers = determine_knockout_qualifiers(group_results)
        
        # 3. Knockout Stage
        # Round of 32
        round_32_pairings = generate_bracket_pairings(qualifiers)
        r32_winners = self._run_knockout_round(round_32_pairings, "R32")
        
        # Round of 16
        r16_pairings = generate_bracket_pairings(r32_winners)
        r16_winners = self._run_knockout_round(r16_pairings, "R16")
        
        # Quarter Finals
        qf_pairings = generate_bracket_pairings(r16_winners)
        qf_winners = self._run_knockout_round(qf_pairings, "QF")
        
        # Semi Finals
        sf_pairings = generate_bracket_pairings(qf_winners)
        sf_winners = self._run_knockout_round(sf_pairings, "SF")
        
        # Final
        final_pairings = generate_bracket_pairings(sf_winners)
        champion = self._run_knockout_round(final_pairings, "Final")[0]
        
        return {
            'champion': champion,
            'group_results': group_results,
            'qualifiers': qualifiers
        }

    def _run_knockout_round(self, pairings: List[Tuple[str, str]], stage_name: str) -> List[str]:
        winners = []
        for home, away in pairings:
            h_elo = self.team_map[home]['elo']
            a_elo = self.team_map[away]['elo']
            
            hs, as_ = simulate_match(self.model, home, away, h_elo, a_elo)
            
            # Tie-breaking (Penalties assumed coin flip probability based on ELO or just random)
            # For simplicity, if draw, re-sim or coin flip.
            if hs == as_:
                # Simple random winner if draw
                # Or re-simulate extra time?
                # Let's say higher ELO has slight edge in PKs? 
                # Let's just flip a coin for now
                if random.random() > 0.5:
                    winner = home
                else:
                    winner = away
            elif hs > as_:
                winner = home
            else:
                winner = away
                
            winners.append(winner)
        return winners
