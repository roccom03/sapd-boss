"""Test di ResultSet: inserimento, tabelle, curve, scrittura e lettura JSON Lines."""

import pytest

from boss_bench.schema import (
    Detection,
    MetricResult,
    ResultSet,
    SchemaValidationError,
)

from .conftest import ESEMPIO_VALIDO, metadati

MAP50 = "mAP@.50"


def _insieme(meta) -> ResultSet:
    rs = ResultSet()
    rs.add_run(meta)
    rid = meta.run_id
    rs.add_metric(rid, [], MetricResult(MAP50, "torchmetrics", 0.5))
    rs.add_metric(rid, [("fog", 3)], MetricResult(MAP50, "torchmetrics", 0.3))
    rs.add_metric(rid, [("fog", 1)], MetricResult(MAP50, "torchmetrics", 0.45))
    rs.add_metric(rid, [("rain", 2), ("fog", 1)], MetricResult(MAP50, "torchmetrics", 0.2))
    rs.add_prediction(rid, "img-1", [], [Detection([0, 0, 10, 10], "persona è", 0.9)])
    return rs


def test_metadata_metric_table(meta):
    rs = _insieme(meta)
    assert rs.metadata() == {"schema": "boss.perception/0.1", "runs": {"run-1": meta.to_dict()}}
    tabella = rs.metric_table()
    assert len(tabella) == 4
    assert tabella[0] == {
        "run_id": "run-1",
        "network": "rete-fittizia",
        "dataset": "dataset-fittizio",
        "condition": "clean",
        "perturbations": [],
        "metric": MAP50,
        "library": "torchmetrics",
        "value": 0.5,
    }
    assert tabella[3]["condition"] == "rain@2+fog@1"


def test_curves_con_punto_pulito_e_senza_composizioni(meta):
    curve = _insieme(meta).curves()
    assert len(curve) == 1
    curva = curve[0]
    assert curva["perturbation"] == "fog"
    assert curva["network"] == "rete-fittizia"
    assert curva["library"] == "torchmetrics"
    assert curva["points"] == [(0, 0.5), (1, 0.45), (3, 0.3)]


def test_curves_senza_pulito(meta):
    rs = ResultSet()
    rs.add_run(meta)
    rs.add_metric("run-1", [("fog", 2)], MetricResult(MAP50, "torchmetrics", 0.3))
    assert rs.curves()[0]["points"] == [(2, 0.3)]


def test_run_id_non_dichiarato(meta):
    rs = ResultSet()
    with pytest.raises(SchemaValidationError) as exc:
        rs.add_metric("run-1", [], MetricResult(MAP50, "torchmetrics", 0.5))
    assert exc.value.field == "run_id"


def test_duplicati_rifiutati(meta):
    rs = _insieme(meta)
    with pytest.raises(SchemaValidationError, match="già presente"):
        rs.add_run(meta)
    with pytest.raises(SchemaValidationError, match="già presente"):
        rs.add_metric("run-1", [("fog", 3)], MetricResult(MAP50, "altra", 0.1))
    with pytest.raises(SchemaValidationError, match="già presenti"):
        rs.add_prediction("run-1", "img-1", [], [])


def test_add_prediction_argomenti_non_validi(meta):
    rs = ResultSet()
    rs.add_run(meta)
    with pytest.raises(SchemaValidationError) as exc:
        rs.add_prediction("run-1", "img", [], [{"box": [0, 0, 1, 1]}])
    assert exc.value.field == "detections[0]"
    with pytest.raises(SchemaValidationError) as exc:
        rs.add_prediction("run-1", "img", [], [], latency_ms={"inference": -1.0})
    assert exc.value.field == "latency_ms.inference"
    with pytest.raises(SchemaValidationError) as exc:
        rs.add_prediction("run-1", "img", [("fog", 9)], [])
    assert exc.value.field == "perturbations[0].severity"


def test_extend_unisce_esecuzioni(meta):
    a = _insieme(meta)
    b = _insieme(metadati(run_id="run-2", network="altra-rete"))
    a.extend(b)
    assert [m.run_id for m in a.runs()] == ["run-1", "run-2"]
    assert {c["network"] for c in a.curves()} == {"rete-fittizia", "altra-rete"}
    with pytest.raises(SchemaValidationError, match="già presente"):
        a.extend(b)


def test_andata_e_ritorno_jsonl_utf8(meta, tmp_path):
    rs = _insieme(meta)
    rs.add_prediction("run-1", "img-2", [("fog", 1)], [], latency_ms={"inference": 3})
    percorso = tmp_path / "risultati.jsonl"
    assert rs.to_jsonl(percorso) == len(rs) == 7
    testo = percorso.read_text(encoding="utf-8")
    assert "persona è" in testo  # UTF-8, non sequenze \u
    assert testo.endswith("\n") and len(testo.splitlines()) == 7
    letto = ResultSet.from_jsonl(percorso)
    assert list(letto.records()) == list(rs.records())
    assert letto.predictions()[1]["latency_ms"] == {"inference": 3.0}


def test_to_jsonl_insieme_vuoto_non_scrive(tmp_path):
    percorso = tmp_path / "vuoto.jsonl"
    with pytest.raises(SchemaValidationError, match="insieme vuoto"):
        ResultSet().to_jsonl(percorso)
    assert not percorso.exists()


def test_esempio_valido_si_rilegge_identico():
    rs = ResultSet.from_jsonl(ESEMPIO_VALIDO)
    assert len(rs) == 12
    from boss_bench.schema.jsonl import dumps_record

    righe = [dumps_record(r) for r in rs.records()]
    assert righe == ESEMPIO_VALIDO.read_text(encoding="utf-8").splitlines()
