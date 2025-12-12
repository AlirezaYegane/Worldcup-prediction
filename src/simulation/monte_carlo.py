
import pandas as pd
from collections import Counter
from src.simulation.tournament_sim import WorldCupSimulation

def run_monte_carlo(teams, model, n_simulations=1000):
    """
    Run N simulations and aggregate results.
    """
    champions = []
    
    for i in range(n_simulations):
        if (i+1) % 100 == 0:
            print(f"Simulation {i+1}/{n_simulations}")
            
        sim = WorldCupSimulation(teams, model)
        results = sim.simulate_tournament()
        champions.append(results['champion'])
        
    # Aggregate
    counts = Counter(champions)
    df = pd.DataFrame.from_dict(counts, orient='index', columns=['Wins']).reset_index()
    df.columns = ['Team', 'Wins']
    df['Win_Prob'] = df['Wins'] / n_simulations
    df = df.sort_values('Wins', ascending=False).reset_index(drop=True)
    
    return df
