"""Test di ``scripts/confronta_riproduzione.py``: confronto della riproduzione con i risultati (RNF7)."""

import importlib.util
import json
from pathlib import Path

import pytest

RADICE = Path(__file__).resolve().parents[2]
RUN = {"schema": "boss.perception/0.1", "record": "run", "run_id": "r__d", "commit": "aaa", "seed": 0}


def _script():
    spec = importlib.util.spec_from_file_location("confronta_riproduzione", RADICE / "scripts" / "confronta_riproduzione.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def _pred(immagine, punteggio=0.5, box=(1.0, 2.0, 3.0, 4.0), label="cat"):
    return {"record": "prediction", "run_id": "r__d", "image_id": immagine, "perturbations": [],
            "detections": [{"box": list(box), "label": label, "score": punteggio}]}


def _metrica(nome, valore):
    return {"record": "metric", "run_id": "r__d", "perturbations": [], "name": nome, "library": "x", "value": valore}


def _scrivi(percorso: Path, righe):
    percorso.parent.mkdir(parents=True, exist_ok=True)
    percorso.write_text("".join(json.dumps(r) + "\n" for r in righe), encoding="utf-8")


def _copie(tmp_path, riproduzione, completo_nel_riferimento=True, gia=1):
    rif, rip = tmp_path / "rif", tmp_path / "rip"
    originale = [RUN, _pred("a"), _pred("b"), _metrica("mAP@.50", 0.5), _metrica("ECE", 0.1)]
    if completo_nel_riferimento:
        _scrivi(rif / "results" / "s" / "r__d.jsonl", originale)
    else:
        _scrivi(rif / "results" / "s" / "r__d.metriche.jsonl", [r for r in originale if r["record"] != "prediction"])
    _scrivi(rip / "results" / "s" / "r__d.jsonl", riproduzione)
    registro = [{"run_id": "vecchio", "results_path": "x", "commit": "aaa"}] * gia
    registro.append({"run_id": "r__d", "results_path": "results/s/r__d.jsonl", "commit": "bbb"})
    _scrivi(rip / "results" / "run_log.jsonl", registro)
    return rif, rip


def test_riproduzione_identica_a_meno_del_commit(tmp_path):
    nuovo = [{**RUN, "commit": "bbb"}, _pred("a"), _pred("b"), _metrica("mAP@.50", 0.5), _metrica("ECE", 0.1)]
    esito = _script().confronta(*_copie(tmp_path, nuovo), gia_presenti=1)
    assert (esito["esecuzioni"], esito["identiche"], esito["diverse"]) == (1, 1, [])
    assert esito["record_confrontati"] == 5 and esito["commit_riproduzione"] == ["bbb"]


def test_scarti_numerici_misurati(tmp_path):
    nuovo = [RUN, _pred("a", punteggio=0.5000005, box=(1.0, 2.0, 3.0000003, 4.0)), _pred("b"),
             _metrica("mAP@.50", 0.5), _metrica("ECE", 0.1 + 2e-10)]
    esito = _script().confronta(*_copie(tmp_path, nuovo), gia_presenti=1)
    assert esito["diverse"] == ["r__d (s)"] and esito["record_diversi"] == 2
    (dettaglio,) = esito["dettaglio"]
    assert dettaglio["metriche_diverse"] == ["ECE"]
    assert dettaglio["scarti_massimi"]["metrica_assoluto"] == pytest.approx(2e-10)
    assert dettaglio["scarti_massimi"]["punteggio_relativo"] == pytest.approx(1e-6, rel=1e-5)
    assert dettaglio["scarti_massimi"]["riquadro_relativo"] == pytest.approx(1e-7, rel=1e-5)


def test_solo_metriche_se_manca_il_file_completo(tmp_path):
    nuovo = [RUN, _pred("a", punteggio=0.9), _metrica("mAP@.50", 0.5), _metrica("ECE", 0.1)]
    esito = _script().confronta(*_copie(tmp_path, nuovo, completo_nel_riferimento=False), gia_presenti=1)
    assert esito["dettaglio"][0]["confronto"] == "solo metriche" and esito["identiche"] == 1


@pytest.mark.parametrize(
    ("nuovo", "messaggio"),
    [
        ([RUN, _pred("a"), _metrica("mAP@.50", 0.5), _metrica("ECE", 0.1)], "record diversi"),
        ([RUN, _pred("a", label="dog"), _pred("b"), _metrica("mAP@.50", 0.5), _metrica("ECE", 0.1)], "classi o numero"),
        ([{**RUN, "seed": 1}, _pred("a"), _pred("b"), _metrica("mAP@.50", 0.5), _metrica("ECE", 0.1)], "seed"),
    ],
)
def test_differenze_non_numeriche_fermano_lo_script(tmp_path, nuovo, messaggio):
    with pytest.raises(ValueError, match=messaggio):
        _script().confronta(*_copie(tmp_path, nuovo), gia_presenti=1)


def test_file_mancante(tmp_path):
    rif, rip = _copie(tmp_path, [RUN])
    (rip / "results" / "s" / "r__d.jsonl").unlink()
    with pytest.raises(FileNotFoundError, match="r__d.jsonl"):
        _script().confronta(rif, rip, gia_presenti=1)


def test_serie_dei_costi_esclusa(tmp_path):
    """Le esecuzioni di results/costi non si confrontano: i tempi cambiano a ogni esecuzione."""
    nuovo = [{**RUN, "commit": "bbb"}, _pred("a"), _pred("b"), _metrica("mAP@.50", 0.5), _metrica("ECE", 0.1)]
    rif, rip = _copie(tmp_path, nuovo)
    registro = rip / "results" / "run_log.jsonl"
    with registro.open("a", encoding="utf-8", newline="\n") as f:
        f.write(json.dumps({"run_id": "yolov8n__coco_val2017", "results_path": "results/costi/yolov8n__coco_val2017.jsonl",
                            "commit": "bbb"}) + "\n")
    esito = _script().confronta(rif, rip, gia_presenti=1)
    assert (esito["esecuzioni"], esito["identiche"]) == (1, 1)
    assert esito["escluse"] == ["yolov8n__coco_val2017 (costi)"]
