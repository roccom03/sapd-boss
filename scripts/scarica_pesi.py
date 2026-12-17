"""Scarica in ``weights/`` i pesi elencati in ``configs/weights.yaml`` e ne verifica l'hash.

I file già presenti non si riscaricano, ma il loro hash si controlla comunque. Un hash
diverso interrompe l'esecuzione con un errore (RNF1, RNF8).

Uso::

    python scripts/scarica_pesi.py
"""

import sys
import urllib.request
from pathlib import Path

import yaml

from boss_bench.domain.detectors import WeightsError, check_weights

RADICE = Path(__file__).resolve().parent.parent
ELENCO = RADICE / "configs" / "weights.yaml"
CARTELLA = RADICE / "weights"


def scarica(url: str, destinazione: Path) -> None:
    """Scarica un file in un nome temporaneo e lo rinomina solo a download finito.

    Args:
        url: Indirizzo del file.
        destinazione: Percorso finale.
    """
    parziale = destinazione.with_suffix(destinazione.suffix + ".parziale")
    with urllib.request.urlopen(url) as risposta, open(parziale, "wb") as f:
        while blocco := risposta.read(1 << 20):
            f.write(blocco)
    parziale.replace(destinazione)


def main() -> None:
    """Scarica e verifica tutti i pesi dell'elenco."""
    elenco = yaml.safe_load(ELENCO.read_text(encoding="utf-8"))
    CARTELLA.mkdir(exist_ok=True)
    for nome, voce in elenco.items():
        percorso = CARTELLA / voce["file"]
        if not percorso.is_file():
            print(f"{nome}: scarico {voce['url']}")
            scarica(voce["url"], percorso)
        try:
            check_weights(percorso, voce["sha256"])
        except WeightsError as errore:
            sys.exit(f"{nome}: {errore}. Cancellare il file e riprovare.")
        print(f"{nome}: {percorso.name} verificato")


if __name__ == "__main__":
    main()
