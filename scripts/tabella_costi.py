"""Genera la tabella LaTeX del costo delle reti (RNF10) dai file in ``results/``.

Legge le metriche della serie ``results/costi`` (``configs/experiments/costi.yaml``): mediana
dei millisecondi per stadio, 95° percentile del totale, memoria di picco del processo e
mAP@.50, più il numero di parametri da ``results/parametri_reti.json``. Il processore e i
thread vengono dal campo ``runtime`` delle esecuzioni e finiscono nella didascalia. In testa al
file ci sono i file sorgente e il comando (RNF6). Un valore mancante o due esecuzioni su
macchine diverse fermano lo script con un errore.

Uso::

    python scripts/tabella_costi.py --root . --uscita docs/latex/tabelle
"""

import argparse
import json
from pathlib import Path

RETI = {"faster_rcnn": "Faster R-CNN", "ssdlite": "SSDlite", "yolov8n": "YOLOv8n", "yolo11n": "YOLO11n"}
"""Reti nell'ordine delle colonne, con il nome mostrato (lo stesso di ``parametri_reti.json``)."""

RIGHE = {
    "latency_ms_median_preprocess": ("pre-elaborazione, mediana", 1),
    "latency_ms_median_model": ("modello, mediana", 1),
    "latency_ms_median_postprocess": ("post-elaborazione, mediana", 1),
    "latency_ms_median_total": ("totale, mediana", 1),
    "latency_ms_p95_total": ("totale, 95° percentile", 1),
}
"""Metriche dei tempi, con il nome della riga e le cifre decimali."""

SERIE = "results/costi"
COMANDO = "python scripts/tabella_costi.py --root . --uscita docs/latex/tabelle"


def leggi(root: Path) -> tuple[dict[tuple[str, str], float], set[str]]:
    """Legge metriche e ``runtime`` della serie dei costi.

    Args:
        root: Radice del repository.

    Returns:
        I valori indicizzati da ``(rete, metrica)``, solo per la condizione pulita, e
        l'insieme dei ``runtime`` delle esecuzioni.

    Raises:
        FileNotFoundError: Se la serie non ha file di metriche.
    """
    file = sorted((root / SERIE).glob("*.metriche.jsonl"))
    if not file:
        raise FileNotFoundError(f"nessun file *.metriche.jsonl in {root / SERIE}")
    valori: dict[tuple[str, str], float] = {}
    runtime: set[str] = set()
    for percorso in file:
        for riga in percorso.read_text(encoding="utf-8").splitlines():
            record = json.loads(riga)
            rete = record["run_id"].split("__", 1)[0]
            if record["record"] == "run":
                runtime.add(record["runtime"].split("; ", 1)[-1])
            elif record["record"] == "metric" and not record["perturbations"]:
                valori[(rete, record["name"])] = record["value"]
    return valori, runtime


def numero(valore: float, cifre: int) -> str:
    """Numero con la virgola decimale."""
    return f"{valore:.{cifre}f}".replace(".", ",")


def valore(valori: dict, rete: str, metrica: str) -> float:
    """Un valore della serie.

    Raises:
        KeyError: Se manca.
    """
    if (rete, metrica) not in valori:
        raise KeyError(f"manca {metrica} per {rete} in {SERIE}")
    return valori[(rete, metrica)]


def tabella(root: Path) -> str:
    """Compone la tabella dei costi.

    Raises:
        KeyError: Se manca un valore.
        ValueError: Se le esecuzioni non hanno la stessa macchina e gli stessi thread.
    """
    valori, runtime = leggi(root)
    if len(runtime) != 1:
        raise ValueError(f"le esecuzioni di {SERIE} non hanno la stessa macchina: {sorted(runtime)}")
    (macchina,) = runtime
    parametri = json.loads((root / "results" / "parametri_reti.json").read_text(encoding="utf-8"))["reti"]
    righe = ["parametri (milioni) & " + " & ".join(numero(parametri[n]["parametri"] / 1e6, 1) for n in RETI.values()) + "\\\\"]
    righe.append("\\midrule")
    righe.append(f"\\multicolumn{{{len(RETI) + 1}}}{{@{{}}l}}{{\\textit{{Tempo per immagine (ms)}}}}\\\\")
    for metrica, (nome, cifre) in RIGHE.items():
        righe.append(f"{nome} & " + " & ".join(numero(valore(valori, r, metrica), cifre) for r in RETI) + "\\\\")
    righe.append("\\midrule")
    righe.append("memoria di picco (MB) & " + " & ".join(numero(valore(valori, r, "peak_memory_MB"), 0) for r in RETI) + "\\\\")
    righe.append("mAP@.50 & " + " & ".join(numero(valore(valori, r, "mAP@.50"), 3) for r in RETI) + "\\\\")
    colonne = " & ".join(f"\\textbf{{{n}}}" for n in RETI.values())
    didascalia = (
        "Costo delle reti sulle 500 immagini pulite di COCO val2017 (prime per id), una rete per "
        f"processo, dopo 10 inferenze di riscaldamento; {macchina}. Il modello comprende il "
        "ridimensionamento e la NMS fatti dalla libreria della rete; la memoria è il picco della "
        "memoria residente del processo, con dataset e valutazione."
    )
    sorgenti = [f"{SERIE}/*.metriche.jsonl", "results/parametri_reti.json"]
    return (
        "% Generata da scripts/tabella_costi.py: non modificare a mano.\n"
        f"% Comando: {COMANDO}\n"
        + "".join(f"% Sorgente: {s}\n" for s in sorgenti)
        + "\\begin{table}[H]\n"
        + f"\\caption[Costo delle reti sulla CPU]{{{didascalia}}}\n\\label{{tab:val-costi}}\n"
        + "\\centering\n\\footnotesize\n"
        + "\\begin{tabularx}{\\textwidth}{@{}>{\\raggedright\\arraybackslash}X" + "r" * len(RETI) + "@{}}\n"
        + "\\toprule\n"
        + f"\\textbf{{Misura}} & {colonne}\\\\\n\\midrule\n"
        + "\n".join(righe)
        + "\n\\bottomrule\n\\end{tabularx}\n\\end{table}\n"
    )


def main(argv: list[str] | None = None) -> list[Path]:
    """Scrive la tabella nella cartella d'uscita.

    Args:
        argv: Argomenti della riga di comando; ``None`` usa quelli del processo.

    Returns:
        Il file scritto.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path("."), help="radice con la cartella results/")
    parser.add_argument("--uscita", type=Path, default=Path("docs/latex/tabelle"), help="cartella delle tabelle")
    args = parser.parse_args(argv)
    args.uscita.mkdir(parents=True, exist_ok=True)
    percorso = args.uscita / "validazione_costi.tex"
    percorso.write_text(tabella(args.root), encoding="utf-8", newline="\n")
    return [percorso]


if __name__ == "__main__":
    for percorso in main():
        print(percorso)
