"""Scarica in ``weights/`` i pesi elencati in ``configs/weights.yaml`` e ne verifica l'hash.

I file già presenti non si riscaricano, ma il loro hash si controlla comunque. Un hash
diverso interrompe l'esecuzione con un errore (RNF1, RNF8). Lo stesso passo è il primo di
``boss-bench reproduce``.

Uso::

    python scripts/scarica_pesi.py
"""

import sys
from pathlib import Path

from boss_bench.application.reproduce import fetch_weights
from boss_bench.domain.detectors import WeightsError

RADICE = Path(__file__).resolve().parent.parent


def main() -> None:
    """Scarica e verifica tutti i pesi dell'elenco."""
    try:
        fetch_weights(RADICE / "configs" / "weights.yaml", RADICE / "weights")
    except WeightsError as errore:
        sys.exit(f"{errore}. Cancellare il file e riprovare.")


if __name__ == "__main__":
    main()
