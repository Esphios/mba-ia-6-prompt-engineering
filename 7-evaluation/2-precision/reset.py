"""Dry-run by default; explicit name and UUID required for deletion."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from shared.reset import run_reset

DATASET_NAME = "evaluation_precision_dataset"

if __name__ == "__main__":
    run_reset(DATASET_NAME)
