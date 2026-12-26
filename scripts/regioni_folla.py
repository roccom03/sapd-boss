"""Misura l'effetto delle regioni "folla" sulla mAP@.50 e sui cali dei dati reali.

Cityscapes (e quindi Foggy Cityscapes), ACDC e COCO annotano alcuni gruppi di oggetti come
un'unica regione, senza istanze separate: i ``cargroup`` di Cityscapes, le annotazioni
``iscrowd`` di COCO e ACDC. La valutazione COCO ignora un rilevamento che non trova un oggetto
e cade in una di queste regioni (intersezione su area del rilevamento almeno 0,50); il banco
invece le scarta dalla verità di riferimento, perché il formato ``boss.perception/0.1`` non ha
un campo per segnalarle, e quel rilevamento conta come falso positivo.

Lo script rilegge i file completi dei risultati e calcola, per ogni esecuzione su un dataset
con regioni folla e per ogni condizione, la mAP@.50 nei due modi con ``pycocotools``:

* ``map50``: come il banco, regioni folla assenti. Lo script controlla che coincida con
  :func:`~boss_bench.output.bootstrap.ap50`, cioè con il valore degli intervalli;
* ``map50_folla_ignorata``: regioni folla con ``iscrowd = 1``, come nella valutazione COCO.

Per i confronti appaiati (le condizioni perturbate rispetto alla pulita della stessa
esecuzione e le coppie di dataset ``paired`` di ``configs/intervalli.yaml``) scrive il calo
relativo ``(rif - conf) / rif`` nei due modi. L'ultima riga riassume gli scarti massimi.

Le immagini si visitano nell'ordine dei campioni del dataset, lo stesso di
``scripts/intervalli.py``: con punteggi a pari merito l'ordine cambia l'accumulo della
precisione, quindi solo così ``map50`` coincide esattamente con il valore degli intervalli.
Le esecuzioni nelle cartelle ``prova-*`` (prove di sviluppo, fuori dalle serie) si saltano.

Uscita: ``results/regioni_folla.jsonl``. Un file, un'immagine o un dataset mancante fermano lo
script con un errore.

Uso::

    python scripts/regioni_folla.py --root . --archivio ../sapd-boss-risultati
"""

from __future__ import annotations

import argparse
import contextlib
import io
import json
import sys
from collections.abc import Iterable
from pathlib import Path
from typing import Any

import numpy as np
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval

from boss_bench.output.bootstrap import ap50, match_image
from boss_bench.schema import Detection, condition_label

sys.path.insert(0, str(Path(__file__).resolve().parent))
from intervalli import apri_risultati, leggi_configurazione, leggi_registro  # noqa: E402

#: Scarto ammesso tra la mAP@.50 di ``pycocotools`` e quella di :func:`ap50` (precisione doppia).
TOLLERANZA = 1e-9

#: Condizione delle immagini senza perturbazioni.
PULITO = condition_label(())

Immagini = dict[str, list[Detection]]


def ap50_coco(rilevamenti: Immagini, verita: Immagini, folla: Immagini) -> float:
    """mAP@.50 di ``pycocotools`` (101 punti, 100 rilevamenti per immagine e classe, tutte le aree).

    Args:
        rilevamenti: Rilevamenti per immagine, solo delle classi annotate.
        verita: Oggetti annotati per immagine; definisce l'insieme delle immagini e, con
            l'ordine delle chiavi, l'ordine di valutazione.
        folla: Regioni folla per immagine, passate con ``iscrowd = 1``; vuoto per valutare
            come il banco.

    Returns:
        La media delle AP sulle classi con almeno un oggetto annotato.

    Raises:
        ValueError: Se nessun oggetto è annotato o un'immagine non è in ``verita``.
    """
    estranee = (rilevamenti.keys() | folla.keys()) - verita.keys()
    if estranee:
        raise ValueError(f"immagini non nel dataset: {sorted(estranee)[:3]}")
    classi = sorted({g.label for v in (*verita.values(), *folla.values()) for g in v})
    if not any(verita.values()):
        raise ValueError("nessun oggetto annotato: la mAP@.50 non è definita")
    id_classe = {c: i + 1 for i, c in enumerate(classi)}
    id_immagine = {nome: i + 1 for i, nome in enumerate(verita)}

    def xywh(box: tuple[float, ...]) -> list[float]:
        return [box[0], box[1], box[2] - box[0], box[3] - box[1]]

    annotazioni = []
    for nome, oggetti in verita.items():
        for g, crowd in [(g, 0) for g in oggetti] + [(g, 1) for g in folla.get(nome, [])]:
            w, h = g.box[2] - g.box[0], g.box[3] - g.box[1]
            annotazioni.append({
                "id": len(annotazioni) + 1, "image_id": id_immagine[nome], "category_id": id_classe[g.label],
                "bbox": xywh(g.box), "area": w * h, "iscrowd": crowd,
            })
    gt = COCO()
    gt.dataset = {
        "images": [{"id": i} for i in id_immagine.values()],
        "annotations": annotazioni,
        "categories": [{"id": i, "name": c} for c, i in id_classe.items()],
    }
    silenzio = io.StringIO()
    with contextlib.redirect_stdout(silenzio):
        gt.createIndex()
    predetti = [
        {"image_id": id_immagine[nome], "category_id": id_classe[d.label], "bbox": xywh(d.box), "score": d.score}
        for nome in verita for d in rilevamenti.get(nome, []) if d.label in id_classe
    ]
    if not predetti:
        return 0.0
    with contextlib.redirect_stdout(silenzio):
        dt = gt.loadRes(predetti)
        valutazione = COCOeval(gt, dt, "bbox")
        valutazione.params.iouThrs = np.array([0.5])
        valutazione.params.maxDets = [100]
        valutazione.params.areaRng = [[0.0, 1e10]]
        valutazione.params.areaRngLbl = ["all"]
        valutazione.evaluate()
        valutazione.accumulate()
    precisione = valutazione.eval["precision"][0, :, :, 0, 0]
    return float(precisione[precisione > -1].mean())


def leggi_condizioni(
    righe: Iterable[str], verita: Immagini, annotate: frozenset[str], origine: str
) -> dict[str, Immagini]:
    """Raggruppa i rilevamenti del file completo per condizione e immagine.

    Args:
        righe: Righe del file completo dei risultati.
        verita: Oggetti annotati per immagine.
        annotate: Classi annotate dal dataset; gli altri rilevamenti si scartano.
        origine: Nome del file, per i messaggi d'errore.

    Returns:
        Da etichetta della condizione ai rilevamenti per immagine.

    Raises:
        ValueError: Se un'immagine non è nel dataset o una condizione non le ha tutte.
    """
    condizioni: dict[str, Immagini] = {}
    for riga in righe:
        if '"prediction"' not in riga:
            continue
        record = json.loads(riga)
        if record.get("record") != "prediction":
            continue
        if record["image_id"] not in verita:
            raise ValueError(f"{origine}: l'immagine {record['image_id']!r} non è nel dataset")
        condizione = condition_label(tuple((p["name"], p["severity"]) for p in record["perturbations"]))
        condizioni.setdefault(condizione, {})[record["image_id"]] = [
            Detection(tuple(d["box"]), d["label"], d["score"]) for d in record["detections"] if d["label"] in annotate
        ]
    if not condizioni:
        raise ValueError(f"{origine}: nessun rilevamento nel file")
    for condizione, immagini in condizioni.items():
        if immagini.keys() != verita.keys():
            raise ValueError(
                f"{origine}: la condizione {condizione} ha {len(immagini)} immagini, il dataset {len(verita)}"
            )
    return condizioni


def valuta(rilevamenti: Immagini, verita: Immagini, folla: Immagini, origine: str) -> tuple[float, float]:
    """mAP@.50 come il banco e con le regioni folla ignorate, con il controllo su :func:`ap50`.

    Args:
        rilevamenti: Rilevamenti per immagine di una condizione.
        verita: Oggetti annotati per immagine, nell'ordine dei campioni.
        folla: Regioni folla per immagine.
        origine: File e condizione, per i messaggi d'errore.

    Returns:
        La coppia ``(map50, map50_folla_ignorata)``.

    Raises:
        ValueError: Se la mAP@.50 di ``pycocotools`` senza regioni folla non coincide con
            quella del bootstrap.
    """
    base = ap50_coco(rilevamenti, verita, {})
    controllo = ap50([match_image(rilevamenti[n], verita[n]) for n in verita])
    if abs(base - controllo) > TOLLERANZA:
        raise ValueError(f"{origine}: mAP@.50 di pycocotools {base} diversa da ap50 {controllo}")
    return base, ap50_coco(rilevamenti, verita, folla)


def calo(riferimento: float, valore: float) -> float:
    """Calo relativo ``(riferimento - valore) / riferimento``.

    Args:
        riferimento: mAP@.50 di riferimento.
        valore: mAP@.50 da confrontare.

    Returns:
        Il calo relativo, negativo se il valore supera il riferimento.

    Raises:
        ValueError: Se il riferimento è nullo.
    """
    if riferimento == 0:
        raise ValueError("mAP@.50 di riferimento nulla: il calo relativo non è definito")
    return (riferimento - valore) / riferimento


def riga_confronto(rete: str, rif: dict[str, Any], conf: dict[str, Any]) -> dict[str, Any]:
    """Confronto appaiato tra due valori dello stesso file o di due dataset appaiati.

    Args:
        rete: Nome della rete.
        rif: Riga ``valore`` di riferimento.
        conf: Riga ``valore`` da confrontare.

    Returns:
        La riga ``confronto`` con i due cali relativi e la loro differenza in punti.
    """
    a = calo(rif["map50"], conf["map50"])
    b = calo(rif["map50_folla_ignorata"], conf["map50_folla_ignorata"])
    return {
        "tipo": "confronto", "rete": rete,
        "riferimento": {"dataset": rif["dataset"], "condizione": rif["condizione"]},
        "confronto": {"dataset": conf["dataset"], "condizione": conf["condizione"]},
        "misura": "calo relativo della mAP@.50: (rif - conf) / rif",
        "calo": a, "calo_folla_ignorata": b, "differenza_punti": 100 * (b - a),
    }


def sintesi(righe: list[dict[str, Any]]) -> dict[str, Any]:
    """Riga finale con gli scarti massimi, in valore assoluto.

    Args:
        righe: Righe ``valore`` e ``confronto`` già calcolate.

    Returns:
        La riga ``sintesi``.

    Raises:
        ValueError: Se mancano valori o confronti.
    """
    valori = [r for r in righe if r["tipo"] == "valore"]
    confronti = [r for r in righe if r["tipo"] == "confronto"]
    if not valori or not confronti:
        raise ValueError("servono valori e confronti per la sintesi")
    v = max(valori, key=lambda r: abs(r["differenza"]))
    c = max(confronti, key=lambda r: abs(r["differenza_punti"]))
    return {
        "tipo": "sintesi", "valori": len(valori), "confronti": len(confronti),
        "massima_differenza_map50": {
            k: v[k] for k in ("rete", "dataset", "condizione", "map50", "map50_folla_ignorata", "differenza")
        },
        "massima_differenza_calo_punti": {
            k: c[k] for k in ("rete", "riferimento", "confronto", "calo", "calo_folla_ignorata", "differenza_punti")
        },
        "differenza_media_map50": float(np.mean([r["differenza"] for r in valori])),
    }


def main(argv: list[str] | None = None) -> Path:
    """Punto d'ingresso da riga di comando.

    Args:
        argv: Argomenti della riga di comando; ``None`` per quelli del processo.

    Returns:
        Il percorso del file scritto.
    """
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=Path("."), help="radice del repository")
    parser.add_argument("--registro", type=Path, default=Path("results/run_log.jsonl"))
    parser.add_argument("--config", type=Path, default=Path("configs/intervalli.yaml"), help="coppie paired")
    parser.add_argument("--archivio", type=Path, help="cartella con i file completi in gzip")
    parser.add_argument("--uscita", type=Path, default=Path("results/regioni_folla.jsonl"))
    args = parser.parse_args(argv)

    from boss_bench.application.commands import Components  # import lento: solo da riga di comando

    root = args.root.resolve()
    componenti = Components.from_directory(root)
    coppie = leggi_configurazione(root / args.config)["paired"]
    dati: dict[tuple[str, Any], tuple[Immagini, Immagini, frozenset[str]]] = {}
    righe: list[dict[str, Any]] = []
    pulite: dict[tuple[str, str], dict[str, Any]] = {}
    for percorso, esecuzione in leggi_registro(root / args.registro).items():
        if any(parte.startswith("prova-") for parte in Path(percorso).parts):
            continue
        dataset, max_images = esecuzione["config"]["dataset"], esecuzione["config"].get("max_images")
        if (dataset, max_images) not in dati:
            adattatore = componenti.datasets.create(dataset, max_images=max_images)
            folla = adattatore.crowd_regions()
            verita = {s.image_id: list(s.ground_truth) for s in adattatore.samples()} if folla else {}
            dati[(dataset, max_images)] = (verita, folla, adattatore.annotated_classes)
        verita, folla, annotate = dati[(dataset, max_images)]
        if not folla:
            continue
        rete = esecuzione["config"]["network"]
        condizioni = leggi_condizioni(apri_risultati(root, percorso, args.archivio), verita, annotate, percorso)
        valori = {}
        for condizione, rilevamenti in condizioni.items():
            base, ignorata = valuta(rilevamenti, verita, folla, f"{percorso} [{condizione}]")
            valori[condizione] = {
                "tipo": "valore", "rete": rete, "dataset": dataset, "condizione": condizione,
                "immagini": len(verita), "immagini_con_folla": len(folla),
                "regioni_folla": sum(map(len, folla.values())),
                "map50": base, "map50_folla_ignorata": ignorata, "differenza": ignorata - base,
                "fonti": [percorso], "commit": esecuzione["commit"],
            }
            righe.append(valori[condizione])
        if PULITO in valori:
            pulite[(rete, dataset)] = valori[PULITO]
            righe += [riga_confronto(rete, valori[PULITO], v) for c, v in valori.items() if c != PULITO]
        print(f"{percorso}: {len(condizioni)} condizioni", flush=True)
    for coppia in coppie:
        for (rete, dataset), rif in sorted(pulite.items()):
            if dataset == coppia["reference"] and (rete, coppia["target"]) in pulite:
                righe.append(riga_confronto(rete, rif, pulite[(rete, coppia["target"])]))
    righe.append(sintesi(righe))
    uscita = root / args.uscita
    uscita.parent.mkdir(parents=True, exist_ok=True)
    with uscita.open("w", encoding="utf-8", newline="\n") as file:
        for riga in righe:
            file.write(json.dumps(riga, ensure_ascii=False, sort_keys=True) + "\n")
    print(f"scritto {args.uscita} ({len(righe)} righe)")
    return uscita


if __name__ == "__main__":
    main()
