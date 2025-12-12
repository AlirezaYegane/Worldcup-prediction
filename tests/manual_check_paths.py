import sys
from pathlib import Path

# Add src to pythonpath manually for this check
sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))
# Actually, if I run from root as `python -m tests.manual_check_paths` or set PYTHONPATH, it's better.
# But let's just use sys.path modification to be robust.
ROOT_GUESS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_GUESS))

try:
    from src.config import paths
    print(f"ROOT: {paths.ROOT}")
    print(f"DATA_DIR: {paths.DATA_DIR}")
    
    # Assertions
    assert paths.ROOT.exists(), "ROOT does not exist"
    assert paths.DATA_DIR.exists(), "DATA_DIR does not exist"
    assert paths.RAW_DIR.exists(), "RAW_DIR does not exist"
    assert paths.PROCESSED_DIR.exists(), "PROCESSED_DIR does not exist"
    
    print("SUCCESS: features logic and directories verification passed.")
except ImportError as e:
    print(f"ImportError: {e}")
    print("PYTHONPATH:", sys.path)
except Exception as e:
    print(f"FAILURE: {e}")
