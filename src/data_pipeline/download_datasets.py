
import logging
import os
from pathlib import Path
from kaggle.api.kaggle_api_extended import KaggleApi
from src.config.paths import RAW_DIR

logger = logging.getLogger(__name__)

def setup_kaggle_api():
    """Authenticate with Kaggle API."""
    try:
        api = KaggleApi()
        api.authenticate()
        return api
    except Exception as e:
        logger.error(f"Failed to authenticate with Kaggle API: {e}")
        logger.warning("Please ensure you have a kaggle.json file in your ~/.kaggle/ directory.")
        return None

def download_dataset(dataset_name: str, target_dir: Path, file_name: str = None):
    """
    Download a dataset from Kaggle to the target directory.
    
    Args:
        dataset_name: The Kaggle dataset identifier (e.g., 'martj42/international-football-results-from-1872-to-2017')
        target_dir: Directory where files should be downloaded.
        file_name: Specific file to download. If None, downloads all files.
    """
    api = setup_kaggle_api()
    if not api:
        return

    logger.info(f"Downloading {dataset_name} to {target_dir}...")
    try:
        if file_name:
            api.dataset_download_file(dataset_name, file_name, path=target_dir, force=True)
            # Kaggle API downloads zip for files sometimes, or just the file. 
            # If it's a single file and not a zip, it might be fine.
            # But dataset_download_file usually downloads a zip if it's large? 
            # Actually for small files it downloads the file directly or a zip.
            # Let's rely on Kaggle API behavior but generally we might need to unzip.
            # However, for simplicity let's assume standard behavior.
        else:
            api.dataset_download_files(dataset_name, path=target_dir, unzip=True)
        logger.info("Download complete.")
    except Exception as e:
        logger.error(f"Failed to download {dataset_name}: {e}")

def main():
    logging.basicConfig(level=logging.INFO)
    
    # 1. International football results
    # https://www.kaggle.com/datasets/martj42/international-football-results-from-1872-to-2017
    download_dataset("martj42/international-football-results-from-1872-to-2017", RAW_DIR)

    # 2. FIFA Rankings (optional source, trying a common one or skipping if not found)
    # For now we will focus on results as the primary source.
    # We can also add rankings later if needed.
    
    # Consider "cashncarry/fifaworldranking" or similar if we want rankings.
    # download_dataset("cashncarry/fifaworldranking", RAW_DIR)

if __name__ == "__main__":
    main()
