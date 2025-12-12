from pathlib import Path
from src.config import paths

def test_paths_exist():
    """Test that all key directories exist."""
    assert paths.ROOT.exists()
    assert paths.DATA_DIR.exists()
    assert paths.RAW_DIR.exists()
    assert paths.EXTERNAL_DIR.exists()
    assert paths.PROCESSED_DIR.exists()

def test_root_is_absolute():
    """Test that ROOT is an absolute path."""
    assert paths.ROOT.is_absolute()
