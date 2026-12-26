"""Conta i parametri delle reti candidate e scrive ``results/parametri_reti.json``.

Le reti si costruiscono dalla sola architettura, senza scaricare pesi: il numero di
parametri non dipende dai pesi. Le varianti sono quelle usate dal banco, con il numero
di classi predefinito (80 per Ultralytics, 91 per torchvision, come i pesi COCO).

Lo script riscrive il file a ogni esecuzione (cambia almeno la data); ``--uscita`` scrive
altrove, per esempio per confrontare i conteggi senza toccare quello del repository.

Uso::

    python scripts/conta_parametri_reti.py [--uscita results/parametri_reti.json]
"""

import argparse
import json
import platform
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

import torch
from torchvision.models import detection
from ultralytics import YOLO

USCITA = Path(__file__).resolve().parent.parent / "results" / "parametri_reti.json"


def conta_parametri(modello: torch.nn.Module) -> int:
    """Restituisce il numero totale di parametri di un modello.

    Args:
        modello: Modulo PyTorch.

    Returns:
        Somma degli elementi di tutti i tensori di parametri.
    """
    return sum(p.numel() for p in modello.parameters())


def reti() -> dict[str, dict[str, object]]:
    """Costruisce le reti senza pesi e ne conta i parametri.

    Returns:
        Per ogni rete: libreria, costruttore usato e numero di parametri.
    """
    candidate = {
        "YOLOv8n": ("ultralytics", "YOLO('yolov8n.yaml')", lambda: YOLO("yolov8n.yaml").model),
        "YOLO11n": ("ultralytics", "YOLO('yolo11n.yaml')", lambda: YOLO("yolo11n.yaml").model),
        "SSDlite": (
            "torchvision",
            "ssdlite320_mobilenet_v3_large",
            lambda: detection.ssdlite320_mobilenet_v3_large(weights=None, weights_backbone=None),
        ),
        "Faster R-CNN": (
            "torchvision",
            "fasterrcnn_mobilenet_v3_large_320_fpn",
            lambda: detection.fasterrcnn_mobilenet_v3_large_320_fpn(
                weights=None, weights_backbone=None
            ),
        ),
        "RetinaNet (scartata)": (
            "torchvision",
            "retinanet_resnet50_fpn_v2",
            lambda: detection.retinanet_resnet50_fpn_v2(weights=None, weights_backbone=None),
        ),
    }
    return {
        nome: {"libreria": lib, "costruttore": cost, "parametri": conta_parametri(crea())}
        for nome, (lib, cost, crea) in candidate.items()
    }


def main(argv: list[str] | None = None) -> Path:
    """Scrive il conteggio con le versioni delle librerie usate.

    Args:
        argv: Argomenti della riga di comando; ``None`` usa quelli del processo.

    Returns:
        Il percorso del file scritto.
    """
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--uscita", type=Path, default=USCITA, help="file JSON da scrivere")
    uscita = parser.parse_args(argv).uscita
    risultato = {
        "descrizione": "Numero di parametri delle reti, architettura senza pesi",
        "data": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "python": platform.python_version(),
        "librerie": {p: version(p) for p in ("torch", "torchvision", "ultralytics")},
        "reti": reti(),
    }
    uscita.parent.mkdir(parents=True, exist_ok=True)
    uscita.write_text(json.dumps(risultato, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(f"Scritto {uscita}")
    return uscita


if __name__ == "__main__":
    main()
