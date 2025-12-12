from pathlib import Path
from typing import Union
import pandas as pd
from src.utils.logging_utils import get_logger

logger = get_logger(__name__)

def read_csv(path: Union[str, Path], **kwargs) -> pd.DataFrame:
    """Read a CSV file into a DataFrame, with logging."""
    path = Path(path)
    logger.info(f"Reading CSV from {path}")
    return pd.read_csv(path, **kwargs)

def write_parquet(df: pd.DataFrame, path: Union[str, Path]) -> None:
    """Write a DataFrame to a Parquet file, with logging."""
    path = Path(path)
    logger.info(f"Writing Parquet to {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(path, index=False)
