"""Genera le tabelle LaTeX del capitolo Conclusioni dai file delle metriche in ``results/``.

Ogni tabella riporta la mAP@.50 e, dove c'è un riferimento pulito sulle stesse scene, la
variazione relativa rispetto a esso, negativa quando la rete peggiora. In testa a ogni file generato ci sono i file sorgente e il
comando che l'ha prodotto (RNF6). Un valore mancante ferma lo script con un errore.

Uso::

    python scripts/tabelle_conclusioni.py --root . --uscita docs/latex/tabelle
"""

import argparse
import json
from pathlib import Path

METRICA = "mAP@.50"
"""Metrica riportata nelle tabelle."""

RETI = {"faster_rcnn": "Faster R-CNN", "ssdlite": "SSDlite", "yolov8n": "YOLOv8n", "yolo11n": "YOLO11n"}
"""Reti nell'ordine delle colonne, con il nome mostrato."""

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

LUCI = ["low", "ambient", "object", "single", "weak", "strong", "screen", "window", "shadow", "twilight"]
"""Tipi di illuminazione di ExDark."""

MANCATI_GRANDI = "MissRate[large, score>=0.25, IoU>=0.50]"
"""Nome della quota di oggetti grandi mancati nei file delle metriche."""

CONDIZIONI_ACDC = {"fog": "nebbia", "night": "notte", "rain": "pioggia", "snow": "neve"}
"""Condizioni di ACDC con il nome mostrato."""

COMANDO = "python scripts/tabelle_conclusioni.py --root . --uscita docs/latex/tabelle"


def leggi_metriche(
    cartella: Path, metrica: str = METRICA
) -> dict[tuple[str, str, tuple[tuple[str, int], ...]], float]:
    """Legge una metrica, di norma la mAP@.50, da tutti i ``*.metriche.jsonl`` di una cartella.

    Args:
        cartella: Cartella di una serie, per esempio ``results/reali``.
        metrica: Nome della metrica nei record ``metric``.

    Returns:
        Valori indicizzati da ``(rete, dataset, condizione)``; la condizione pulita è ``()``.

    Raises:
        FileNotFoundError: Se la cartella non contiene file di metriche.
    """
    file = sorted(cartella.glob("*.metriche.jsonl"))
    if not file:
        raise FileNotFoundError(f"nessun file *.metriche.jsonl in {cartella}")
    valori = {}
    for percorso in file:
        for riga in percorso.read_text(encoding="utf-8").splitlines():
            record = json.loads(riga)
            if record["record"] != "metric" or record["name"] != metrica:
                continue
            rete, dataset = record["run_id"].split("__", 1)
            condizione = tuple((p["name"], p["severity"]) for p in record["perturbations"])
            valori[(rete, dataset, condizione)] = record["value"]
    return valori


def immagini(archivio: dict, percorso: str) -> int:
    """Numero di immagini di un'esecuzione senza perturbazioni, dai record ``prediction``.

    Args:
        archivio: Contenuto di ``results/archivio.json``.
        percorso: Percorso del file completo, come chiave dell'archivio.

    Returns:
        Il numero di record ``prediction``, uno per immagine.

    Raises:
        KeyError: Se il file non è nell'archivio.
    """
    return archivio["file"][percorso]["record"]["prediction"]


def percentuale(valore: float) -> str:
    """Formatta una quota tra 0 e 1 come percentuale intera."""
    return f"{round(100 * valore)}\\%"


def coppia(valori: dict, riferimento: tuple, confronto: tuple, formato) -> str:
    """Una cella ``riferimento → confronto`` con il formato dato.

    Raises:
        KeyError: Se manca uno dei due valori.
    """
    for chiave in (riferimento, confronto):
        if chiave not in valori:
            raise KeyError(f"manca il valore per {chiave}")
    return f"{formato(valori[riferimento])} $\\to$ {formato(valori[confronto])}"


def numero(valore: float) -> str:
    """Formatta un valore con tre decimali e la virgola."""
    return f"{valore:.3f}".replace(".", ",")


def variazione(valore: float, riferimento: float) -> str:
    """Formatta la variazione relativa rispetto al riferimento, in percentuale intera.

    Il segno è quello di ``valore - riferimento``: un peggioramento è negativo. Le tabelle
    della Validazione riportano invece il calo ``(riferimento - valore) / riferimento``,
    positivo quando la rete peggiora; le didascalie lo dicono.
    """
    percento = round(100 * (valore - riferimento) / riferimento)
    segno = "$-$" if percento < 0 else "+"
    return f"{segno}{abs(percento)}\\%"


def cella(valori: dict, chiave: tuple, riferimento: tuple | None = None) -> str:
    """Una cella con il valore e, se c'è un riferimento, la variazione relativa.

    Raises:
        KeyError: Se manca il valore o il riferimento.
    """
    if chiave not in valori:
        raise KeyError(f"manca {METRICA} per {chiave}")
    testo = numero(valori[chiave])
    if riferimento is not None:
        if riferimento not in valori:
            raise KeyError(f"manca il riferimento {riferimento}")
        testo += f" ({variazione(valori[chiave], valori[riferimento])})"
    return testo


def intestazione(sorgenti: list[str]) -> str:
    """Commento LaTeX con sorgenti e comando (RNF6)."""
    righe = ["% Generata da scripts/tabelle_conclusioni.py: non modificare a mano.", f"% Comando: {COMANDO}"]
    righe += [f"% Sorgente: {s}" for s in sorgenti]
    return "\n".join(righe) + "\n"


def tabella(etichetta: str, breve: str, didascalia: str, prima: str, righe: list[str], sorgenti: list[str]) -> str:
    """Compone una tabella con la prima colonna di testo e una colonna per rete.

    La didascalia sta in alto; ``breve`` è la voce dell'elenco delle tabelle.
    """
    colonne = " & ".join(f"\\textbf{{{n}}}" for n in RETI.values())
    corpo = "\n".join(righe)
    return (
        intestazione(sorgenti)
        + "\\begin{table}[H]\n"
        + f"\\caption[{breve}]{{{didascalia}}}\n\\label{{{etichetta}}}\n"
        + "\\centering\n\\footnotesize\n"
        + "\\begin{tabularx}{\\textwidth}{@{}>{\\raggedright\\arraybackslash}X" + "r" * len(RETI) + "@{}}\n"
        + "\\toprule\n"
        + f"\\textbf{{{prima}}} & {colonne}\\\\\n\\midrule\n"
        + corpo
        + "\n\\bottomrule\n\\end{tabularx}\n\\end{table}\n"
    )


def riga(nome: str, celle: list[str]) -> str:
    """Una riga della tabella."""
    return f"{nome} & " + " & ".join(celle) + "\\\\"


def tabella_reali(root: Path, archivio: dict) -> str:
    """Cityscapes con e senza nebbia e BDD100K con un fattore alla volta."""
    v = leggi_metriche(root / "results" / "cityscapes_riferimento")
    v |= leggi_metriche(root / "results" / "reali")
    v |= leggi_metriche(root / "results" / "bdd100k_fattori")
    righe = [f"\\multicolumn{{{len(RETI) + 1}}}{{@{{}}l}}{{\\textit{{Cityscapes, validazione}}}}\\\\"]
    rif = "cityscapes_val"
    n = immagini(archivio, f"results/cityscapes_riferimento/yolov8n__{rif}.jsonl")
    righe.append(riga(f"senza nebbia ({n})", [cella(v, (r, rif, ())) for r in RETI]))
    for beta in ("0.005", "0.01", "0.02"):
        ds = f"foggy_cityscapes_beta{beta}"
        righe.append(riga(f"nebbia, $\\beta={beta.replace('.', '{,}')}$", [cella(v, (r, ds, ()), (r, rif, ())) for r in RETI]))
    righe.append("\\midrule")
    righe.append(f"\\multicolumn{{{len(RETI) + 1}}}{{@{{}}l}}{{\\textit{{BDD100K, validazione}}}}\\\\")
    rif = "bdd100k_clear_day"
    nomi = {"bdd100k_clear_day": "giorno sereno", "bdd100k_clear_night": "notte serena",
            "bdd100k_rainy_day": "pioggia di giorno", "bdd100k_snowy_day": "neve di giorno"}
    for ds, nome in nomi.items():
        n = immagini(archivio, f"results/bdd100k_fattori/yolov8n__{ds}.jsonl")
        confronto = None if ds == rif else rif
        righe.append(riga(f"{nome} ({n})", [cella(v, (r, ds, ()), (r, confronto, ()) if confronto else None) for r in RETI]))
    return tabella(
        "tab:concl-reali",
        "mAP@.50 nelle condizioni avverse di Cityscapes e BDD100K",
        "mAP@.50 nelle condizioni avverse con un riferimento sulle stesse scene o sullo stesso dataset, "
        "con il numero di immagini; tra parentesi la variazione relativa rispetto al riferimento "
        "(senza nebbia, giorno sereno), negativa quando la rete peggiora.",
        "Condizione", righe,
        ["results/cityscapes_riferimento/*.metriche.jsonl", "results/reali/*.metriche.jsonl",
         "results/bdd100k_fattori/*.metriche.jsonl", "results/archivio.json (numero di immagini)"],
    )


def tabella_sintetiche(root: Path) -> str:
    """HomeObjects-3K con le perturbazioni da sole e le tre combinazioni."""
    v = leggi_metriche(root / "results" / "homeobjects_perturbate")
    c = leggi_metriche(root / "results" / "homeobjects_combinate")
    ds = "homeobjects_val"
    righe = [riga("pulito", [cella(v, (r, ds, ())) for r in RETI])]
    for nome, mostrato in PERTURBAZIONI.items():
        for intensita in (3, 5):
            righe.append(riga(f"{mostrato}, {intensita}", [cella(v, (r, ds, ((nome, intensita),)), (r, ds, ())) for r in RETI]))
    righe.append("\\midrule")
    combinazioni = {
        (("rain", 3), ("darkness", 3)): "pioggia + buio, 3",
        (("fog", 3), ("darkness", 3)): "nebbia + buio, 3",
        (("darkness", 3), ("gaussian_noise", 3)): "buio + rumore, 3",
    }
    for condizione, mostrato in combinazioni.items():
        righe.append(riga(mostrato, [cella(c, (r, ds, condizione), (r, ds, ())) for r in RETI]))
    return tabella(
        "tab:concl-sintetiche",
        "mAP@.50 su HomeObjects-3K con le perturbazioni sintetiche",
        "mAP@.50 su HomeObjects-3K (validazione, 403 immagini) con le perturbazioni sintetiche alle "
        "intensità 3 e 5 e con tre combinazioni all'intensità 3; tra parentesi la variazione "
        "relativa rispetto alle stesse immagini pulite, negativa quando la rete peggiora. Sfocatura: da movimento; rumore: gaussiano.",
        "Condizione, intensità", righe,
        ["results/homeobjects_perturbate/*.metriche.jsonl", "results/homeobjects_combinate/*.metriche.jsonl"],
    )


def tabella_exdark(root: Path, archivio: dict) -> str:
    """ExDark diviso per tipo di illuminazione, dal migliore al peggiore in media."""
    v = leggi_metriche(root / "results" / "exdark_luce")
    media = {luce: sum(v[(r, f"exdark_test_{luce}", ())] for r in RETI) / len(RETI) for luce in LUCI}
    righe = []
    for luce in sorted(LUCI, key=media.get, reverse=True):
        ds = f"exdark_test_{luce}"
        n = immagini(archivio, f"results/exdark_luce/yolov8n__{ds}.jsonl")
        righe.append(riga(f"\\texttt{{{luce}}} ({n})", [cella(v, (r, ds, ())) for r in RETI]))
    return tabella(
        "tab:concl-exdark",
        "mAP@.50 su ExDark per tipo di illuminazione",
        "mAP@.50 sul test di ExDark diviso per tipo di illuminazione, ordinato per media sulle "
        "quattro reti; tra parentesi il numero di immagini. ExDark non ha una controparte con buona luce.",
        "Illuminazione (immagini)", righe,
        ["results/exdark_luce/*.metriche.jsonl", "results/archivio.json (numero di immagini)"],
    )


def tabella_acdc(root: Path, archivio: dict) -> str:
    """ACDC a coppie: mAP@.50 complessiva e quota di oggetti grandi mancati, riferimento → avversa."""
    cartella = root / "results" / "acdc_coppie"
    blocchi = {
        "mAP@.50, tutte le dimensioni": (leggi_metriche(cartella), numero),
        "Quota di oggetti grandi mancati": (leggi_metriche(cartella, MANCATI_GRANDI), percentuale),
    }
    righe = []
    for titolo, (v, formato) in blocchi.items():
        if righe:
            righe.append("\\midrule")
        righe.append(f"\\multicolumn{{{len(RETI) + 1}}}{{@{{}}l}}{{\\textit{{{titolo}}}}}\\\\")
        for condizione, nome in CONDIZIONI_ACDC.items():
            avversa = f"acdc_{condizione}_val"
            n = immagini(archivio, f"results/acdc_coppie/yolov8n__{avversa}.jsonl")
            celle = [coppia(v, (r, f"{avversa}_ref", ()), (r, avversa, ()), formato) for r in RETI]
            righe.append(riga(f"{nome} ({n})", celle))
    return tabella(
        "tab:concl-acdc",
        "ACDC: riferimento e condizione avversa",
        "ACDC, validazione: gli stessi luoghi in buone condizioni (riferimento) e nella condizione "
        "avversa, nella forma riferimento $\\to$ avversa; tra parentesi il numero di coppie con "
        "entrambe le versioni annotate. Oggetti grandi: area oltre $96^2$ pixel; mancato: nessuna "
        "predizione con confidenza almeno 0,25 e IoU almeno 0,5.",
        "Condizione (coppie)", righe,
        ["results/acdc_coppie/*.metriche.jsonl", "results/archivio.json (numero di coppie)"],
    )


def main(argv: list[str] | None = None) -> list[Path]:
    """Scrive le quattro tabelle nella cartella d'uscita.

    Args:
        argv: Argomenti della riga di comando; ``None`` usa quelli del processo.

    Returns:
        I file scritti.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path("."), help="radice con la cartella results/")
    parser.add_argument("--uscita", type=Path, default=Path("docs/latex/tabelle"), help="cartella delle tabelle")
    args = parser.parse_args(argv)
    archivio = json.loads((args.root / "results" / "archivio.json").read_text(encoding="utf-8"))
    tabelle = {
        "conclusioni_reali.tex": tabella_reali(args.root, archivio),
        "conclusioni_sintetiche.tex": tabella_sintetiche(args.root),
        "conclusioni_exdark.tex": tabella_exdark(args.root, archivio),
        "conclusioni_acdc.tex": tabella_acdc(args.root, archivio),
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
