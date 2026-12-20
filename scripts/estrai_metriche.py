"""Estrae le metriche dai file dei risultati e scrive l'archivio dei file completi.

I file prodotti da ``boss-bench run`` contengono i metadati, le metriche e tutti i
rilevamenti: su BDD100K di notte superano i 100 MB, il limite di GitHub. Nel repository
vanno quindi solo le metriche, mentre i file completi restano fuori ma sono identificati
dal loro SHA-256.

Per ogni esecuzione elencata nel registro ``results/run_log.jsonl`` lo script:

1. valida il file completo con :func:`boss_bench.schema.validate_file`;
2. scrive accanto ``<nome>.metriche.jsonl`` con i soli record ``run`` e ``metric``, copiati
   byte per byte, e valida anche questo;
3. se è indicata una cartella d'archivio, vi copia il file completo compresso con gzip.

Alla fine scrive ``results/archivio.json`` con, per ogni file completo, SHA-256,
dimensione, numero di record per tipo e commit dell'esecuzione. Un file mancante o non
valido ferma lo script con un errore.

Uso::

    python scripts/estrai_metriche.py --root . --archivio ../sapd-boss-risultati
"""

import argparse
import gzip
import hashlib
import json
import shutil
from collections import Counter
from pathlib import Path
from typing import Any

from boss_bench.schema import validate_file

SUFFISSO = ".metriche.jsonl"
"""Suffisso dei file con le sole metriche, i soli tracciati in git."""

RECORD_TENUTI = frozenset({"run", "metric"})
"""Tipi di record copiati nel file delle metriche."""


def file_dal_registro(registro: Path) -> list[str]:
    """Legge i percorsi dei file dei risultati dal registro delle esecuzioni.

    Se un file compare più volte (esecuzione ripetuta) lo si tiene una volta sola, nella
    posizione della prima comparsa: il file su disco è comunque quello dell'ultima.

    Args:
        registro: File ``run_log.jsonl``.

    Returns:
        I valori ``results_path`` del registro, senza ripetizioni.

    Raises:
        FileNotFoundError: Se il registro non esiste.
        ValueError: Se una riga non ha ``results_path``.
    """
    percorsi: dict[str, None] = {}
    with registro.open(encoding="utf-8") as righe:
        for numero, riga in enumerate(righe, start=1):
            voce = json.loads(riga)
            if "results_path" not in voce:
                raise ValueError(f"{registro}:{numero}: manca results_path")
            percorsi.setdefault(voce["results_path"], None)
    return list(percorsi)


def estrai(completo: Path) -> dict[str, Any]:
    """Valida un file completo e scrive accanto il file con le sole metriche.

    Args:
        completo: File JSON Lines prodotto da un esperimento.

    Returns:
        Descrizione del file completo: SHA-256, byte, record per tipo e commit.

    Raises:
        FileNotFoundError: Se il file non esiste.
        SchemaValidationError: Se il file completo o quello estratto non sono validi.
        ValueError: Se il file non contiene metriche.
    """
    validate_file(completo)
    metriche = completo.with_name(completo.name.removesuffix(".jsonl") + SUFFISSO)
    sha = hashlib.sha256()
    conteggio: Counter[str] = Counter()
    commit: set[str] = set()
    with completo.open("rb") as sorgente, metriche.open("wb") as uscita:
        for riga in sorgente:
            sha.update(riga)
            record = json.loads(riga)
            conteggio[record["record"]] += 1
            if record["record"] == "run":
                commit.add(record["commit"])
            if record["record"] in RECORD_TENUTI:
                uscita.write(riga)
    if conteggio["metric"] == 0:
        metriche.unlink()
        raise ValueError(f"{completo}: nessun record metric da estrarre")
    validate_file(metriche)
    return {
        "metriche": metriche.name,
        "sha256": sha.hexdigest(),
        "byte": completo.stat().st_size,
        "record": dict(sorted(conteggio.items())),
        "commit": sorted(commit),
    }


def archivia(completo: Path, cartella: Path, nome: str, sha256: str) -> Path:
    """Copia un file completo, compresso con gzip, nella cartella d'archivio.

    Se nell'archivio c'è già una copia con lo stesso SHA-256 non la riscrive: comprimere di
    nuovo una serie intera richiede minuti.

    Args:
        completo: File da copiare.
        cartella: Radice dell'archivio.
        nome: Percorso relativo del file, ripetuto sotto ``cartella``.
        sha256: Impronta del file completo, per riconoscere una copia già archiviata.

    Returns:
        Il file ``.gz`` dell'archivio.
    """
    destinazione = cartella / (nome + ".gz")
    if destinazione.is_file():
        sha = hashlib.sha256()
        with gzip.open(destinazione, "rb") as copia:
            for blocco in iter(lambda: copia.read(1 << 20), b""):
                sha.update(blocco)
        if sha.hexdigest() == sha256:
            return destinazione
    destinazione.parent.mkdir(parents=True, exist_ok=True)
    with completo.open("rb") as sorgente, gzip.open(destinazione, "wb", compresslevel=9) as uscita:
        shutil.copyfileobj(sorgente, uscita)
    return destinazione


def main(argv: list[str] | None = None) -> dict[str, Any]:
    """Estrae le metriche di tutte le esecuzioni del registro e scrive ``archivio.json``.

    Args:
        argv: Argomenti della riga di comando; ``None`` usa quelli del processo.

    Returns:
        Il contenuto scritto in ``archivio.json``.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path("."), help="radice del repository")
    parser.add_argument("--archivio", type=Path, help="cartella dove copiare i file completi in gzip")
    args = parser.parse_args(argv)

    risultati = args.root / "results"
    voci = {}
    for nome in file_dal_registro(risultati / "run_log.jsonl"):
        voce = estrai(args.root / nome)
        if args.archivio is not None:
            copia = archivia(args.root / nome, args.archivio, nome, voce["sha256"])
            voce["archivio"] = copia.relative_to(args.archivio).as_posix()
        voci[nome] = voce
        print(f"{nome}: {voce['record'].get('metric', 0)} metriche, {voce['byte']} byte")
    archivio = {
        "descrizione": "File completi dei risultati, fuori da git; in git ci sono i *.metriche.jsonl",
        "file": voci,
    }
    (risultati / "archivio.json").write_text(
        json.dumps(archivio, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    return archivio


if __name__ == "__main__":
    main()
