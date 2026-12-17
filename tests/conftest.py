"""Rende importabile ``boss_bench`` da ``src/`` senza installare il pacchetto."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
