"""Test della validazione dei file boss.perception/0.1 (RNF5, RNF8).

Ogni caso non valido parte dal file d'esempio valido, cambia una riga e controlla che l'errore
indichi la riga e il campo giusti.
"""

import json
import math

import pytest
from jsonschema import Draft202012Validator

from boss_bench.schema import (
    SchemaValidationError,
    load_schema,
    validate_file,
    validate_record,
)

from .conftest import ESEMPIO_VALIDO

# Righe del file d'esempio (contando da 1): 1 run, 2-4 prediction, 5-12 metric.
RUN, PRED, PRED_LAT, METRIC = 1, 2, 3, 5


def _scrivi(tmp_path, righe, nome="prova.jsonl"):
    percorso = tmp_path / nome
    percorso.write_text("\n".join(righe) + "\n", encoding="utf-8")
    return percorso


def _modifica(righe, numero, funzione):
    record = json.loads(righe[numero - 1])
    funzione(record)
    nuove = list(righe)
    nuove[numero - 1] = json.dumps(record, ensure_ascii=False)
    return nuove


def test_schema_e_un_json_schema_valido():
    Draft202012Validator.check_schema(load_schema())
    assert load_schema()["title"] == "boss.perception/0.1"


def test_file_d_esempio_valido():
    assert validate_file(ESEMPIO_VALIDO) == 12


def _togli(chiave):
    return lambda r: r.pop(chiave)


def _metti(percorso, valore):
    def funzione(record):
        target = record
        for parte in percorso[:-1]:
            target = target[parte]
        target[percorso[-1]] = valore

    return funzione


CASI = [
    # (descrizione, riga, modifica, campo atteso)
    ("seme mancante", RUN, _togli("seed"), "seed"),
    ("risoluzione mancante (RNF3)", RUN, _togli("input_resolution"), "input_resolution"),
    ("riscaldamento mancante (RNF3)", RUN, _togli("warmup_iterations"), "warmup_iterations"),
    ("commit mancante (RNF6)", RUN, _togli("commit"), "commit"),
    ("licenza mancante (RNF6)", RUN, _togli("dataset_license"), "dataset_license"),
    ("campo non previsto", RUN, _metti(["sed"], 1), "sed"),
    ("versione dello schema errata", RUN, _metti(["schema"], "boss.perception/0.2"), "schema"),
    ("schema mancante", RUN, _togli("schema"), "schema"),
    ("tipo di record sconosciuto", RUN, _metti(["record"], "altro"), "record"),
    ("seme booleano", RUN, _metti(["seed"], True), "seed"),
    ("seme decimale", RUN, _metti(["seed"], 1.0), "seed"),
    ("seme negativo", RUN, _metti(["seed"], -1), "seed"),
    ("versioni librerie vuote", RUN, _metti(["library_versions"], {}), "library_versions"),
    ("versione non testuale", RUN, _metti(["library_versions", "torch"], 2), "library_versions.torch"),
    ("runtime vuoto", RUN, _metti(["runtime"], "  "), "runtime"),
    ("score come testo", PRED, _metti(["detections", 0, "score"], "0.9"), "detections[0].score"),
    ("score oltre 1", PRED, _metti(["detections", 1, "score"], 1.5), "detections[1].score"),
    ("riquadro di tre numeri", PRED, _metti(["detections", 0, "box"], [1, 2, 3]), "detections[0].box"),
    ("riquadro non ordinato", PRED, _metti(["detections", 1, "box"], [50, 6, 5, 60]), "detections[1].box"),
    ("etichetta vuota", PRED, _metti(["detections", 0, "label"], ""), "detections[0].label"),
    ("image_id mancante", PRED, _togli("image_id"), "image_id"),
    ("intensità 6", PRED_LAT, _metti(["perturbations", 0, "severity"], 6), "perturbations[0].severity"),
    ("intensità decimale", PRED_LAT, _metti(["perturbations", 0, "severity"], 3.0), "perturbations[0].severity"),
    ("latenza negativa (RNF10)", PRED_LAT, _metti(["latency_ms", "inference"], -1), "latency_ms.inference"),
    ("latenza vuota (RNF10)", PRED_LAT, _metti(["latency_ms"], {}), "latency_ms"),
    ("valore mancante", METRIC, _togli("value"), "value"),
    ("valore testuale", METRIC, _metti(["value"], "0.5"), "value"),
    ("libreria mancante (RNF2)", METRIC, _togli("library"), "library"),
    ("run_id non dichiarato", METRIC, _metti(["run_id"], "sconosciuto"), "run_id"),
]


@pytest.mark.parametrize(
    ("riga", "modifica", "campo"),
    [c[1:] for c in CASI],
    ids=[c[0] for c in CASI],
)
def test_file_non_valido_indica_riga_e_campo(tmp_path, righe_esempio, riga, modifica, campo):
    percorso = _scrivi(tmp_path, _modifica(righe_esempio, riga, modifica))
    with pytest.raises(SchemaValidationError) as exc:
        validate_file(percorso)
    errore = exc.value
    assert (errore.line, errore.field) == (riga, campo), str(errore)
    assert errore.path == str(percorso)
    assert f"riga {riga}" in str(errore) and f"campo {campo}" in str(errore)


def test_run_dichiarato_dopo_l_uso(tmp_path, righe_esempio):
    righe = righe_esempio[1:] + righe_esempio[:1]
    with pytest.raises(SchemaValidationError) as exc:
        validate_file(_scrivi(tmp_path, righe))
    assert (exc.value.line, exc.value.field) == (1, "run_id")


def test_run_duplicato(tmp_path, righe_esempio):
    righe = righe_esempio + righe_esempio[:1]
    with pytest.raises(SchemaValidationError, match="già presente") as exc:
        validate_file(_scrivi(tmp_path, righe))
    assert exc.value.line == 13


def test_metrica_duplicata(tmp_path, righe_esempio):
    righe = righe_esempio + [righe_esempio[METRIC - 1]]
    with pytest.raises(SchemaValidationError, match="già presente") as exc:
        validate_file(_scrivi(tmp_path, righe))
    assert (exc.value.line, exc.value.field) == (13, "name")


def test_rilevamento_duplicato(tmp_path, righe_esempio):
    righe = righe_esempio + [righe_esempio[PRED - 1]]
    with pytest.raises(SchemaValidationError, match="già presenti") as exc:
        validate_file(_scrivi(tmp_path, righe))
    assert exc.value.line == 13


@pytest.mark.parametrize(
    ("contenuto", "riga", "messaggio"),
    [
        (b'{"value": NaN}\n', 1, "JSON non valido"),
        (b'{"value": Infinity}\n', 1, "JSON non valido"),
        (b'{"schema": "a", "schema": "b"}\n', 1, "chiave ripetuta"),
        (b"{non json\n", 1, "JSON non valido"),
        (b"[1, 2]\n", 1, "atteso un oggetto"),
        (b"\n", 1, "riga vuota"),
        (b"{\"a\": \"\xff\"}\n", 1, "UTF-8"),
    ],
)
def test_errori_di_sintassi(tmp_path, contenuto, riga, messaggio):
    percorso = tmp_path / "rotto.jsonl"
    percorso.write_bytes(contenuto)
    with pytest.raises(SchemaValidationError, match=messaggio) as exc:
        validate_file(percorso)
    assert exc.value.line == riga


def test_riga_vuota_in_mezzo(tmp_path, righe_esempio):
    righe = righe_esempio[:2] + [""] + righe_esempio[2:]
    with pytest.raises(SchemaValidationError, match="riga vuota") as exc:
        validate_file(_scrivi(tmp_path, righe))
    assert exc.value.line == 3


def test_file_vuoto(tmp_path):
    percorso = tmp_path / "vuoto.jsonl"
    percorso.write_bytes(b"")
    with pytest.raises(SchemaValidationError, match="file vuoto"):
        validate_file(percorso)


def test_file_mancante(tmp_path):
    with pytest.raises(FileNotFoundError):
        validate_file(tmp_path / "non_esiste.jsonl")


def test_validate_record_rifiuta_nan_in_memoria(righe_esempio):
    record = json.loads(righe_esempio[METRIC - 1])
    record["value"] = math.nan
    with pytest.raises(SchemaValidationError) as exc:
        validate_record(record, line=5)
    assert (exc.value.line, exc.value.field) == (5, "value")


def test_validate_record_non_oggetto():
    with pytest.raises(SchemaValidationError, match="atteso un oggetto"):
        validate_record([1, 2])
