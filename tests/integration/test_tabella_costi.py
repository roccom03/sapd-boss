"""Test di ``scripts/tabella_costi.py``: tabella dei costi ricavata dai file delle metriche (RNF10)."""

import importlib.util
import json
import shutil
from pathlib import Path

import pytest

RADICE = Path(__file__).resolve().parents[2]
RETI = ["faster_rcnn", "ssdlite", "yolov8n", "yolo11n"]
MACCHINA = "CPU di prova, 4 thread di PyTorch"


def _script():
    spec = importlib.util.spec_from_file_location("tabella_costi", RADICE / "scripts" / "tabella_costi.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def _serie(root: Path, macchine=None, togli=None) -> Path:
    """Una serie finta in ``root/results/costi`` con valori diversi per rete."""
    cartella = root / "results" / "costi"
    cartella.mkdir(parents=True)
    shutil.copy(RADICE / "results" / "parametri_reti.json", root / "results" / "parametri_reti.json")
    for i, rete in enumerate(RETI):
        run_id = f"{rete}__coco_val2017"
        macchina = (macchine or {}).get(rete, MACCHINA)
        righe = [{"record": "run", "run_id": run_id, "runtime": f"PyTorch; {macchina}"}]
        metriche = {
            "latency_ms_median_preprocess": 1.25 + i,
            "latency_ms_median_model": 100.0 + 10 * i,
            "latency_ms_median_postprocess": 0.5,
            "latency_ms_median_total": 102.0 + 10 * i,
            "latency_ms_p95_total": 150.0 + i,
            "peak_memory_MB": 600.4 + i,
            "mAP@.50": 0.5 + i / 100,
        }
        for nome, valore in metriche.items():
            if (rete, nome) != togli:
                righe.append({"record": "metric", "run_id": run_id, "perturbations": [], "name": nome, "value": valore})
        righe.append({"record": "metric", "run_id": run_id, "perturbations": [{"name": "fog", "severity": 1}],
                      "name": "mAP@.50", "value": 0.0})
        (cartella / f"{run_id}.metriche.jsonl").write_text("\n".join(map(json.dumps, righe)) + "\n", encoding="utf-8")
    return root


def test_tabella_con_valori_macchina_e_sorgenti(tmp_path):
    (percorso,) = _script().main(["--root", str(_serie(tmp_path)), "--uscita", str(tmp_path / "tab")])
    testo = percorso.read_text(encoding="utf-8")
    assert percorso.name == "validazione_costi.tex"
    assert "% Sorgente: results/costi/*.metriche.jsonl" in testo
    assert MACCHINA in testo and "\\label{tab:val-costi}" in testo
    assert "modello, mediana & 100,0 & 110,0 & 120,0 & 130,0\\\\" in testo
    assert "memoria di picco (MB) & 600 & 601 & 602 & 603\\\\" in testo
    assert "mAP@.50 & 0,500 & 0,510 & 0,520 & 0,530\\\\" in testo  # solo la condizione pulita
    parametri = json.loads((RADICE / "results" / "parametri_reti.json").read_text(encoding="utf-8"))["reti"]
    attesi = " & ".join(f"{parametri[n]['parametri'] / 1e6:.1f}".replace(".", ",") for n in ("Faster R-CNN", "SSDlite", "YOLOv8n", "YOLO11n"))
    assert f"parametri (milioni) & {attesi}\\\\" in testo


def test_valore_mancante(tmp_path):
    with pytest.raises(KeyError, match="manca latency_ms_p95_total per yolov8n"):
        _script().main(["--root", str(_serie(tmp_path, togli=("yolov8n", "latency_ms_p95_total"))), "--uscita", str(tmp_path / "t")])


def test_macchine_diverse(tmp_path):
    with pytest.raises(ValueError, match="stessa macchina"):
        _script().main(["--root", str(_serie(tmp_path, macchine={"ssdlite": "altra CPU, 8 thread di PyTorch"})), "--uscita", str(tmp_path / "t")])


def test_serie_assente(tmp_path):
    with pytest.raises(FileNotFoundError, match="nessun file"):
        _script().main(["--root", str(tmp_path), "--uscita", str(tmp_path / "t")])


def test_tabella_della_relazione_rigenerata_identica(tmp_path):
    """La tabella in ``docs/latex/tabelle`` è quella che lo script ricava da ``results/`` (RNF6)."""
    (percorso,) = _script().main(["--root", str(RADICE), "--uscita", str(tmp_path)])
    consegnata = RADICE / "docs" / "latex" / "tabelle" / "validazione_costi.tex"
    assert percorso.read_text(encoding="utf-8") == consegnata.read_text(encoding="utf-8")
