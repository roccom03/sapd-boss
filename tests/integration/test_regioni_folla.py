"""Test di ``scripts/regioni_folla.py`` su dati costruiti a mano."""

import importlib.util
import json
from pathlib import Path

import numpy as np
import pytest

from boss_bench.output.bootstrap import ap50, match_image
from boss_bench.schema import Detection

RADICE = Path(__file__).resolve().parents[2]


def _script():
    spec = importlib.util.spec_from_file_location("regioni_folla", RADICE / "scripts" / "regioni_folla.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def D(box, label="car", score=1.0):
    return Detection(tuple(float(x) for x in box), label, score)


VERITA = {"a": [D((0, 0, 10, 10))], "b": [D((0, 0, 20, 20), "person")], "c": []}
FOLLA = {"a": [D((50, 50, 100, 100))]}
RILEVAMENTI = {
    "a": [D((0, 0, 10, 10), score=0.9), D((60, 60, 90, 90), score=0.95), D((200, 200, 210, 210), score=0.99)],
    "b": [D((0, 0, 20, 20), "person", 0.7)],
    "c": [],
}


def test_falso_positivo_nella_regione_folla_ignorato():
    """Auto: due falsi positivi sopra il vero positivo, AP 1/3; ignorando quello nella folla, 1/2."""
    base, ignorata = _script().valuta(RILEVAMENTI, VERITA, FOLLA, "prova")
    assert base == pytest.approx((1 / 3 + 1) / 2)
    assert ignorata == pytest.approx((1 / 2 + 1) / 2)


def test_folla_di_un_altra_classe_o_lontana_non_cambia_nulla():
    modulo = _script()
    base, _ = modulo.valuta(RILEVAMENTI, VERITA, {}, "prova")
    assert modulo.valuta(RILEVAMENTI, VERITA, {"a": [D((50, 50, 100, 100), "person")]}, "prova")[1] == pytest.approx(base)
    assert modulo.valuta(RILEVAMENTI, VERITA, {"a": [D((300, 300, 400, 400))]}, "prova")[1] == pytest.approx(base)


def test_pycocotools_coincide_con_ap50_su_dati_casuali():
    rng = np.random.default_rng(0)
    verita, rilevamenti = {}, {}
    for i in range(30):
        oggetti = [D((x, y, x + w, y + h), rng.choice(["car", "person"]))
                   for x, y, w, h in rng.uniform([0, 0, 20, 20], [300, 300, 120, 120], size=(rng.integers(0, 5), 4))]
        verita[str(i)] = oggetti
        rilevamenti[str(i)] = [
            D(np.array(g.box) + rng.normal(0, 2, 4), g.label, float(rng.uniform())) for g in oggetti if rng.uniform() < 0.8
        ] + [D((x, y, x + 30, y + 30), "car", float(rng.uniform())) for x, y in rng.uniform(0, 300, size=(2, 2))]
    modulo = _script()
    atteso = ap50([match_image(rilevamenti[n], verita[n]) for n in sorted(verita)])
    assert modulo.ap50_coco(rilevamenti, verita, {}) == pytest.approx(atteso, abs=1e-12)


def test_errori_espliciti():
    modulo = _script()
    with pytest.raises(ValueError, match="non nel dataset"):
        modulo.ap50_coco({"z": []}, VERITA, {})
    with pytest.raises(ValueError, match="nessun oggetto"):
        modulo.ap50_coco({"a": []}, {"a": []}, {})
    with pytest.raises(ValueError, match="non è definito"):
        modulo.calo(0.0, 0.1)
    assert modulo.ap50_coco({"a": [], "b": [], "c": []}, VERITA, FOLLA) == 0.0


def _riga(immagine, condizione, rilevamenti):
    return json.dumps({
        "record": "prediction", "image_id": immagine,
        "perturbations": [{"name": n, "severity": s} for n, s in condizione],
        "detections": [{"box": list(d.box), "label": d.label, "score": d.score} for d in rilevamenti],
    })


def test_leggi_condizioni_e_confronti():
    modulo = _script()
    righe = [_riga(n, (), RILEVAMENTI[n]) for n in VERITA] + [_riga(n, (("fog", 3),), []) for n in VERITA]
    righe.append(json.dumps({"record": "metric", "name": "mAP@.50", "value": 0.5}))
    condizioni = modulo.leggi_condizioni(righe, VERITA, frozenset({"car", "person"}), "f.jsonl")
    assert sorted(condizioni) == sorted([modulo.PULITO, modulo.condition_label((("fog", 3),))])
    assert condizioni[modulo.PULITO]["a"] == RILEVAMENTI["a"]
    with pytest.raises(ValueError, match="non è nel dataset"):
        modulo.leggi_condizioni([_riga("z", (), [])], VERITA, frozenset({"car"}), "f.jsonl")
    with pytest.raises(ValueError, match="immagini"):
        modulo.leggi_condizioni([_riga("a", (), [])], VERITA, frozenset({"car"}), "f.jsonl")
    with pytest.raises(ValueError, match="nessun rilevamento"):
        modulo.leggi_condizioni([], VERITA, frozenset({"car"}), "f.jsonl")

    def valore(condizione, base, ignorata):
        return {"tipo": "valore", "rete": "r", "dataset": "d", "condizione": condizione,
                "map50": base, "map50_folla_ignorata": ignorata, "differenza": ignorata - base}

    rif, conf = valore("pulito", 0.5, 0.6), valore("fog=3", 0.4, 0.45)
    confronto = modulo.riga_confronto("r", rif, conf)
    assert confronto["calo"] == pytest.approx(0.2)
    assert confronto["calo_folla_ignorata"] == pytest.approx(0.25)
    assert confronto["differenza_punti"] == pytest.approx(5.0)
    finale = modulo.sintesi([rif, conf, confronto])
    assert finale["massima_differenza_map50"]["differenza"] == pytest.approx(0.1)
    assert finale["massima_differenza_calo_punti"]["differenza_punti"] == pytest.approx(5.0)
    with pytest.raises(ValueError, match="sintesi"):
        modulo.sintesi([rif])


def test_file_dei_risultati_coerente():
    """``results/regioni_folla.jsonl``: valori controllati su ap50 e sintesi coerente con le righe."""
    file = RADICE / "results" / "regioni_folla.jsonl"
    righe = [json.loads(r) for r in file.read_text(encoding="utf-8").splitlines()]
    valori = [r for r in righe if r["tipo"] == "valore"]
    confronti = [r for r in righe if r["tipo"] == "confronto"]
    assert righe[-1] == _script().sintesi(righe[:-1])
    assert all(r["differenza"] == pytest.approx(r["map50_folla_ignorata"] - r["map50"]) for r in valori)
    assert {r["dataset"] for r in valori} >= {"cityscapes_val", "acdc_night_val"}
    assert len(confronti) > 0
