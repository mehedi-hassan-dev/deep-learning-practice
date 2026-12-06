"""প্রজেক্টের গুরুত্বপূর্ণ ফোল্ডারের পথ এক জায়গায় রাখা হয়েছে।"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
MODELS_DIR = PROJECT_ROOT / "models"
RUNS_DIR = PROJECT_ROOT / "runs"

for _d in (DATA_DIR, MODELS_DIR, RUNS_DIR):
    _d.mkdir(exist_ok=True)
