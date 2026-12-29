"""Genera le tabelle LaTeX degli intervalli di confidenza per il capitolo Validazione.

Le tabelle leggono i file scritti da ``scripts/intervalli.py`` in ``results/intervalli/`` e
riportano, per ogni rete, il peggioramento con l'intervallo al 95% nella forma
``valore [basso; alto]``. Un valore positivo vuol dire sempre "peggio". In grassetto i
peggioramenti significativi, cioè con l'intervallo che non contiene lo zero. In testa a ogni
file ci sono le sorgenti e il comando (RNF6).

Tabelle:

- ``validazione_mancati_reali.tex`` (``tab:val-mancati-reali``): aumento della quota di
  oggetti grandi mancati sui dati reali, in punti percentuali;
- ``validazione_map_reali.tex`` (``tab:val-map-reali``): calo della mAP@.50 sui dati reali,
  relativo per i confronti appaiati e assoluto per quelli indipendenti;
- ``validazione_sintetiche.tex`` (``tab:val-sintetiche``): calo relativo della mAP@.50 con
  ogni perturbazione all'intensità 5, su HomeObjects-3K e COCO.

Un intervallo mancante ferma lo script con un errore.

Uso::

    python scripts/tabelle_validazione.py --root . --uscita docs/latex/tabelle
"""

import argparse
import json
from pathlib import Path
from typing import Any

RETI = {"faster_rcnn": "Faster R-CNN", "ssdlite": "SSDlite", "yolov8n": "YOLOv8n", "yolo11n": "YOLO11n"}
"""Reti nell'ordine delle colonne, con il nome mostrato."""

MAP = "mAP@.50"
"""Nome della mAP@.50 negli intervalli."""

MANCATI = "MissRate[large, score>=0.25, IoU>=0.50]"
"""Nome della quota di oggetti grandi mancati negli intervalli."""

PERTURBAZIONI = {
    "rain": "pioggia",
    "fog": "nebbia",
    "darkness": "buio",
    "backlight": "controluce",
    "motion_blur": "sfocatura",
    "gaussian_noise": "rumore",
    "jpeg_compression": "JPEG",
}
"""Perturbazioni sintetiche con il nome mostrato."""

CONFRONTI_REALI = [
    ("Foggy Cityscapes, rispetto a Cityscapes senza nebbia (appaiato)", [
        ("cityscapes_val", "foggy_cityscapes_beta0.005", "nebbia, $\\beta=0{,}005$"),
        ("cityscapes_val", "foggy_cityscapes_beta0.01", "nebbia, $\\beta=0{,}01$"),
        ("cityscapes_val", "foggy_cityscapes_beta0.02", "nebbia, $\\beta=0{,}02$"),
    ]),
    ("BDD100K, rispetto al giorno sereno (immagini diverse)", [
        ("bdd100k_clear_day", "bdd100k_clear_night", "notte serena"),
        ("bdd100k_clear_day", "bdd100k_rainy_day", "pioggia di giorno"),
        ("bdd100k_clear_day", "bdd100k_snowy_day", "neve di giorno"),
    ]),
    ("ACDC, rispetto agli stessi luoghi in buone condizioni (appaiato)", [
        (f"acdc_{c}_val_ref", f"acdc_{c}_val", nome)
        for c, nome in (("fog", "nebbia"), ("night", "notte"), ("rain", "pioggia"), ("snow", "neve"))
    ]),
]
"""Blocchi delle tabelle sui dati reali: titolo e coppie ``(riferimento, confronto, nome)``."""

SERIE_SINTETICHE = {
    "homeobjects_perturbate": ("homeobjects_val", "HomeObjects-3K, validazione"),
    "coco_perturbate": ("coco_val2017", "COCO val2017, prime 500 immagini"),
}
"""Serie sintetiche: file degli intervalli, dataset e titolo del blocco."""

INTENSITA = 5
"""Intensità delle perturbazioni riportata nella tabella sintetica."""

COMANDO = "python scripts/tabelle_validazione.py --root . --uscita docs/latex/tabelle"


def leggi_intervalli(cartella: Path) -> list[dict[str, Any]]:
    """Legge tutti i record degli intervalli di una cartella.

    Args:
        cartella: Di norma ``results/intervalli``.

    Returns:
        I record di tutti i file ``*.jsonl``.

    Raises:
        FileNotFoundError: Se la cartella non contiene file.
    """
    file = sorted(cartella.glob("*.jsonl"))
    if not file:
        raise FileNotFoundError(f"nessun file *.jsonl in {cartella}")
    return [json.loads(riga) for percorso in file for riga in percorso.read_text(encoding="utf-8").splitlines()]


def indice(record: list[dict[str, Any]]) -> dict[tuple[str, str, str, str, str, str], dict[str, Any]]:
    """Indicizza i peggioramenti (appaiati e indipendenti).

    Args:
        record: I record letti da :func:`leggi_intervalli`.

    Returns:
        Da ``(statistica, rete, dataset di riferimento, condizione di riferimento, dataset di
        confronto, condizione di confronto)`` al record.

    Raises:
        ValueError: Se lo stesso confronto compare due volte con valori diversi.
    """
    risultato: dict[tuple[str, str, str, str, str, str], dict[str, Any]] = {}
    for r in record:
        if r["tipo"] == "valore":
            continue
        chiave = (r["statistica"], r["rete"], r["riferimento"]["dataset"], r["riferimento"]["condizione"],
                  r["confronto"]["dataset"], r["confronto"]["condizione"])
        if chiave in risultato and risultato[chiave]["value"] != r["value"]:
            raise ValueError(f"confronto ripetuto con valori diversi: {chiave}")
        risultato[chiave] = r
    return risultato


def cerca(intervalli: dict, statistica: str, rete: str, rif: tuple[str, str], conf: tuple[str, str]) -> dict[str, Any]:
    """Restituisce un peggioramento.

    Raises:
        KeyError: Se l'intervallo non c'è.
    """
    chiave = (statistica, rete, *rif, *conf)
    if chiave not in intervalli:
        raise KeyError(f"manca l'intervallo {chiave}: esegui scripts/intervalli.py sulla serie")
    return intervalli[chiave]


def cella(record: dict[str, Any], scala: float, decimali: int) -> str:
    """Formatta ``valore [basso; alto]``, in grassetto se l'intervallo non contiene lo zero.

    Args:
        record: Record dell'intervallo.
        scala: Fattore per i valori mostrati, 100 per punti o percentuali.
        decimali: Cifre decimali.

    Returns:
        Il testo della cella in LaTeX.
    """
    def numero(x: float) -> str:
        arrotondato = round(x * scala, decimali)
        if arrotondato == 0:  # niente "+0" o "-0": lo zero non ha segno
            arrotondato = 0.0
            return f"{arrotondato:.{decimali}f}".replace(".", "{,}")
        testo = f"{arrotondato:+.{decimali}f}".replace(".", "{,}")
        return testo.replace("-", "$-$")

    testo = f"{numero(record['value'])} [{numero(record['low'])}; {numero(record['high'])}]"
    significativo = record["low"] > 0 or record["high"] < 0
    return f"\\textbf{{{testo}}}" if significativo else testo


def intestazione(sorgenti: list[str]) -> str:
    """Commento LaTeX con sorgenti e comando (RNF6)."""
    righe = ["% Generata da scripts/tabelle_validazione.py: non modificare a mano.", f"% Comando: {COMANDO}"]
    righe += [f"% Sorgente: {s}" for s in sorgenti]
    return "\n".join(righe) + "\n"


def tabella(etichetta: str, breve: str, didascalia: str, prima: str, righe: list[str], sorgenti: list[str]) -> str:
    """Compone una tabella con la prima colonna di testo e una colonna per rete.

    La didascalia sta in alto; ``breve`` è la voce dell'elenco delle tabelle.
    """
    colonne = " & ".join(f"\\textbf{{{n}}}" for n in RETI.values())
    return (
        intestazione(sorgenti)
        + "\\begin{table}[H]\n"
        + f"\\caption[{breve}]{{{didascalia}}}\n\\label{{{etichetta}}}\n"
        + "\\centering\n\\scriptsize\n"
        + "\\begin{tabularx}{\\textwidth}{@{}>{\\raggedright\\arraybackslash}X" + "r" * len(RETI) + "@{}}\n"
        + "\\toprule\n"
        + f"\\textbf{{{prima}}} & {colonne}\\\\\n\\midrule\n"
        + "\n".join(righe)
        + "\n\\bottomrule\n\\end{tabularx}\n\\end{table}\n"
    )


def titolo_blocco(testo: str, primo: bool) -> list[str]:
    """Righe che aprono un blocco della tabella."""
    righe = [] if primo else ["\\midrule"]
    return righe + [f"\\multicolumn{{{len(RETI) + 1}}}{{@{{}}l}}{{\\textit{{{testo}}}}}\\\\"]


def tabella_mancati_reali(intervalli: dict) -> str:
    """Aumento della quota di oggetti grandi mancati sui dati reali, in punti percentuali."""
    righe: list[str] = []
    for i, (titolo, coppie) in enumerate(CONFRONTI_REALI):
        righe += titolo_blocco(titolo, i == 0)
        for rif, conf, nome in coppie:
            celle = [cella(cerca(intervalli, MANCATI, r, (rif, "clean"), (conf, "clean")), 100, 0) for r in RETI]
            righe.append(f"{nome} & " + " & ".join(celle) + "\\\\")
    return tabella(
        "tab:val-mancati-reali",
        "Aumento della quota di oggetti grandi mancati",
        "Aumento della quota di oggetti grandi mancati (area oltre $96^2$ pixel, confidenza almeno "
        "0,25, IoU almeno 0,5) nelle condizioni avverse, in punti percentuali, con l'intervallo di "
        "confidenza al 95\\% (bootstrap sulle immagini, 1000 ricampionamenti). In grassetto gli "
        "aumenti significativi, giudicati sui valori non arrotondati.",
        "Condizione", righe, ["results/intervalli/confronti_*.jsonl"],
    )


def tabella_map_reali(intervalli: dict) -> str:
    """Calo della mAP@.50 sui dati reali: relativo se appaiato, assoluto se indipendente."""
    righe: list[str] = []
    for i, (titolo, coppie) in enumerate(CONFRONTI_REALI):
        righe += titolo_blocco(titolo, i == 0)
        for rif, conf, nome in coppie:
            record = [cerca(intervalli, MAP, r, (rif, "clean"), (conf, "clean")) for r in RETI]
            relativo = record[0]["tipo"] == "appaiato"
            unita = "\\%" if relativo else "punti"
            celle = [cella(x, 100, 0) for x in record]
            righe.append(f"{nome} ({unita}) & " + " & ".join(celle) + "\\\\")
    return tabella(
        "tab:val-map-reali",
        "Calo della mAP@.50 nelle condizioni avverse",
        "Calo della mAP@.50 nelle condizioni avverse con l'intervallo di confidenza al 95\\%: "
        "relativo al riferimento (\\%) per i confronti appaiati sulle stesse scene, differenza "
        "assoluta in punti per BDD100K, dove le immagini sono diverse. Un valore negativo indica "
        "un valore più alto che nel riferimento. In grassetto i cali significativi, giudicati "
        "sui valori non arrotondati.",
        "Condizione", righe, ["results/intervalli/confronti_*.jsonl"],
    )


def tabella_sintetiche(intervalli: dict) -> str:
    """Calo relativo della mAP@.50 con ogni perturbazione all'intensità 5."""
    righe: list[str] = []
    for i, (serie, (dataset, titolo)) in enumerate(SERIE_SINTETICHE.items()):
        righe += titolo_blocco(titolo, i == 0)
        for nome, mostrato in PERTURBAZIONI.items():
            condizione = f"{nome}@{INTENSITA}"
            celle = [cella(cerca(intervalli, MAP, r, (dataset, "clean"), (dataset, condizione)), 100, 0) for r in RETI]
            righe.append(f"{mostrato} & " + " & ".join(celle) + "\\\\")
    return tabella(
        "tab:val-sintetiche",
        f"Calo relativo della mAP@.50 all'intensità {INTENSITA}",
        f"Calo relativo della mAP@.50 (\\%) con ogni perturbazione sintetica all'intensità {INTENSITA}, "
        "rispetto alle stesse immagini pulite, con l'intervallo di confidenza al 95\\% "
        "(bootstrap appaiato sulle immagini). In grassetto i cali significativi, giudicati sui "
        "valori non arrotondati.",
        "Perturbazione", righe,
        [f"results/intervalli/{s}.jsonl" for s in SERIE_SINTETICHE],
    )


def main(argv: list[str] | None = None) -> list[Path]:
    """Scrive le tabelle nella cartella d'uscita.

    Args:
        argv: Argomenti della riga di comando; ``None`` usa quelli del processo.

    Returns:
        I file scritti.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path("."), help="radice con la cartella results/")
    parser.add_argument("--uscita", type=Path, default=Path("docs/latex/tabelle"), help="cartella delle tabelle")
    args = parser.parse_args(argv)
    intervalli = indice(leggi_intervalli(args.root / "results" / "intervalli"))
    tabelle = {
        "validazione_mancati_reali.tex": tabella_mancati_reali(intervalli),
        "validazione_map_reali.tex": tabella_map_reali(intervalli),
        "validazione_sintetiche.tex": tabella_sintetiche(intervalli),
    }
    args.uscita.mkdir(parents=True, exist_ok=True)
    scritti = []
    for nome, testo in tabelle.items():
        percorso = args.uscita / nome
        percorso.write_text(testo, encoding="utf-8", newline="\n")
        scritti.append(percorso)
    return scritti


if __name__ == "__main__":
    for percorso in main():
        print(percorso)
