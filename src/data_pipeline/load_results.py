
import pandas as pd
from pathlib import Path
from src.config.paths import RAW_DIR
import logging

logger = logging.getLogger(__name__)

def load_results(path: Path = RAW_DIR / "results.csv") -> pd.DataFrame:
    """
    Load the international football results dataset.
    
    Args:
        path: Path to the results.csv file.
    
    Returns:
        pd.DataFrame: DataFrame containing match results.
    """
    if not path.exists():
        logger.error(f"File not found: {path}")
        raise FileNotFoundError(f"Please run download_datasets.py or place results.csv in {RAW_DIR}")

    df = pd.read_csv(path)
    
    # Basic preprocessing
    df['date'] = pd.to_datetime(df['date'])
    
    # Filter for reasonable modern era if desired, but we can keep all for now
    # Maybe filter out very old games or non-standard matches if data quality issues arise
    
    logger.info(f"Loaded {len(df)} matches from {path}")
    return df

def get_teams(df: pd.DataFrame) -> list:
    """Get list of unique teams from the results dataframe."""
    home_teams = df['home_team'].unique()
    away_teams = df['away_team'].unique()
    teams = sorted(set(home_teams) | set(away_teams))
    return teams
