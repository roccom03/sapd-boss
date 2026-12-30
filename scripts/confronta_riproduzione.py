"""Confronta una riproduzione completa del piano con i risultati consegnati (RNF7).

``boss-bench reproduce`` eseguito in un'altra copia del repository (per esempio un clone pulito)
riscrive i file dei risultati e aggiunge le sue esecuzioni al registro. Per ogni esecuzione
nuova del registro della riproduzione lo script confronta il file prodotto con quello della
copia di riferimento, record per record, ignorando il commit e le versioni nel record ``run``:

* il file completo, se c'è in entrambe le copie;
* altrimenti il ``*.metriche.jsonl`` della riferimento con i record ``run`` e ``metric`` del
  file completo della riproduzione.

Per i record diversi misura lo scarto massimo: relativo per punteggi e coordinate dei riquadri,
assoluto per le metriche. Scrive l'esito in un file JSON; un file mancante ferma lo script.

Uso::

    python scripts/confronta_riproduzione.py --riferimento . --riproduzione ../sapd-boss-rnf7 \\
        --uscita results/riproduzione_completa.json
"""

import argparse
import json
from pathlib import Path
from typing import Any

IGNORATI_RUN = ("commit",)
"""Campi del record ``run`` che cambiano per costruzione tra due copie."""


def leggi(percorso: Path, tipi: set[str] | None = None) -> list[dict[str, Any]]:
    """Record di un file JSON Lines, eventualmente solo di alcuni tipi."""
    righe = [json.loads(r) for r in percorso.read_text(encoding="utf-8").splitlines() if r.strip()]
    return [r for r in righe if tipi is None or r["record"] in tipi]


def chiave(record: dict[str, Any]) -> tuple:
    """Identità di un record nel file: tipo, condizione e immagine o nome della metrica."""
    condizione = json.dumps(record.get("perturbations", []), sort_keys=True)
    if record["record"] == "prediction":
        return ("prediction", condizione, record["image_id"])
    if record["record"] == "metric":
        return ("metric", condizione, record["name"])
    return ("run",)


def scarto_relativo(a: float, b: float) -> float:
    """Scarto relativo tra due numeri, rispetto al maggiore in valore assoluto."""
    if a == b:
        return 0.0
    return abs(a - b) / max(abs(a), abs(b))


def confronta_record(a: dict[str, Any], b: dict[str, Any]) -> dict[str, float] | None:
    """Confronta due record con la stessa chiave.

    Returns:
        ``None`` se sono uguali, altrimenti gli scarti massimi.

    Raises:
        ValueError: Se differiscono in qualcosa che non è un numero (classi, numero di
            rilevamenti, campi del record ``run``).
    """
    if a["record"] == "run":
        diversi = sorted(k for k in set(a) | set(b) if k not in IGNORATI_RUN and a.get(k) != b.get(k))
        if diversi:
            raise ValueError(f"record run diverso nei campi {diversi}")
        return None
    if a == b:
        return None
    if a["record"] == "metric":
        return {"metrica_assoluto": abs(a["value"] - b["value"])}
    da, db = a["detections"], b["detections"]
    if len(da) != len(db) or [d["label"] for d in da] != [d["label"] for d in db]:
        raise ValueError(f"rilevamenti diversi per l'immagine {a['image_id']}: classi o numero")
    punteggio = max(scarto_relativo(x["score"], y["score"]) for x, y in zip(da, db))
    riquadro = max(scarto_relativo(p, q) for x, y in zip(da, db) for p, q in zip(x["box"], y["box"]))
    return {"punteggio_relativo": punteggio, "riquadro_relativo": riquadro}


def confronta_file(riferimento: Path, riproduzione: Path, tipi: set[str] | None) -> dict[str, Any]:
    """Confronta due file dei risultati.

    Raises:
        ValueError: Se i record non sono gli stessi o differiscono in modo non numerico.
    """
    a = {chiave(r): r for r in leggi(riferimento, tipi)}
    b = {chiave(r): r for r in leggi(riproduzione, tipi)}
    if set(a) != set(b):
        raise ValueError(f"{riproduzione}: record diversi da {riferimento} ({len(set(a) ^ set(b))} chiavi)")
    esito: dict[str, Any] = {"record": len(a), "record_diversi": 0, "metriche_diverse": []}
    massimi: dict[str, float] = {}
    for k in sorted(a, key=str):
        scarti = confronta_record(a[k], b[k])
        if scarti is None:
            continue
        esito["record_diversi"] += 1
        if k[0] == "metric" and a[k]["name"] not in esito["metriche_diverse"]:
            esito["metriche_diverse"].append(a[k]["name"])
        for nome, valore in scarti.items():
            massimi[nome] = max(massimi.get(nome, 0.0), valore)
    esito["scarti_massimi"] = massimi
    return esito


SERIE_ESCLUSE = ("costi",)
"""Serie escluse dal confronto: i loro tempi cambiano a ogni esecuzione e il runtime riporta il processore."""


def confronta(riferimento: Path, riproduzione: Path, gia_presenti: int) -> dict[str, Any]:
    """Confronta tutte le esecuzioni nuove del registro della riproduzione.

    Args:
        riferimento: Radice della copia con i risultati consegnati.
        riproduzione: Radice della copia in cui è stato eseguito ``boss-bench reproduce``.
        gia_presenti: Righe del registro della riproduzione che c'erano già prima.

    Le esecuzioni delle serie in :data:`SERIE_ESCLUSE` sono elencate in ``escluse`` e non confrontate.

    Returns:
        L'esito per esecuzione e il riepilogo.

    Raises:
        FileNotFoundError: Se manca un file da confrontare.
    """
    registro = leggi(riproduzione / "results" / "run_log.jsonl")[gia_presenti:]
    esecuzioni = []
    escluse = []
    for voce in registro:
        serie = voce["results_path"].split("/")[1]
        if serie in SERIE_ESCLUSE:
            escluse.append(f"{voce['run_id']} ({serie})")
            continue
        nuovo = riproduzione / voce["results_path"]
        completo = riferimento / voce["results_path"]
        if completo.is_file():
            originale, tipi, confronto = completo, None, "file completo"
        else:
            originale = completo.with_name(completo.stem + ".metriche.jsonl")
            tipi, confronto = {"run", "metric"}, "solo metriche"
        for percorso in (originale, nuovo):
            if not percorso.is_file():
                raise FileNotFoundError(f"manca {percorso}")
        esito = confronta_file(originale, nuovo, tipi)
        esecuzioni.append({"run_id": voce["run_id"], "file": voce["results_path"], "confronto": confronto,
                           "commit": voce["commit"], **esito})
    diverse = [e for e in esecuzioni if e["record_diversi"]]
    massimi: dict[str, float] = {}
    for e in esecuzioni:
        for nome, valore in e["scarti_massimi"].items():
            massimi[nome] = max(massimi.get(nome, 0.0), valore)
    return {
        "descrizione": "Confronto della riproduzione completa del piano con i risultati consegnati (RNF7)",
        "commit_riproduzione": sorted({e["commit"] for e in esecuzioni}),
        "esecuzioni": len(esecuzioni),
        "identiche": len(esecuzioni) - len(diverse),
        "diverse": [e["run_id"] + " (" + e["file"].split("/")[1] + ")" for e in diverse],
        "escluse": escluse,
        "record_confrontati": sum(e["record"] for e in esecuzioni),
        "record_diversi": sum(e["record_diversi"] for e in esecuzioni),
        "scarti_massimi": massimi,
        "dettaglio": esecuzioni,
    }


def main(argv: list[str] | None = None) -> dict[str, Any]:
    """Esegue il confronto e scrive l'esito.

    Args:
        argv: Argomenti della riga di comando; ``None`` usa quelli del processo.

    Returns:
        L'esito scritto.
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--riferimento", type=Path, default=Path("."), help="copia con i risultati consegnati")
    parser.add_argument("--riproduzione", type=Path, required=True, help="copia in cui è stato eseguito reproduce")
    parser.add_argument("--gia-presenti", type=int, default=136, help="righe del registro precedenti alla riproduzione")
    parser.add_argument("--uscita", type=Path, required=True, help="file JSON dell'esito")
    args = parser.parse_args(argv)
    esito = confronta(args.riferimento, args.riproduzione, args.gia_presenti)
    args.uscita.write_text(json.dumps(esito, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    return esito


if __name__ == "__main__":
    risultato = main()
    print(f"{risultato['identiche']}/{risultato['esecuzioni']} identiche; diverse: {risultato['diverse']}")
