"""Test delle classi del formato: Detection, Sample, MetricResult, RunMetadata."""

import math

import numpy as np
import pytest

from boss_bench.schema import (
    Detection,
    MetricResult,
    RunMetadata,
    Sample,
    SchemaValidationError,
    condition_label,
    normalize_perturbations,
)

from .conftest import metadati

# --- Detection -----------------------------------------------------------------------------


def test_detection_valida_e_andata_ritorno():
    det = Detection([1, 2, 3, 4], "person", 0.5)
    assert det.box == (1.0, 2.0, 3.0, 4.0)
    assert Detection.from_dict(det.to_dict()) == det


def test_detection_accetta_ndarray_e_riquadro_degenere():
    det = Detection(np.array([5.0, 5.0, 5.0, 5.0]), "car", 1.0)
    assert det.box == (5.0, 5.0, 5.0, 5.0)


@pytest.mark.parametrize(
    ("box", "label", "score", "campo"),
    [
        ([1, 2, 3], "person", 0.5, "box"),
        ([3, 2, 1, 4], "person", 0.5, "box"),
        ([1, 4, 3, 2], "person", 0.5, "box"),
        ([1, 2, "3", 4], "person", 0.5, "box[2]"),
        ([1, 2, math.nan, 4], "person", 0.5, "box[2]"),
        ([1, 2, 3, 4], "", 0.5, "label"),
        ([1, 2, 3, 4], 7, 0.5, "label"),
        ([1, 2, 3, 4], "person", 1.5, "score"),
        ([1, 2, 3, 4], "person", -0.1, "score"),
        ([1, 2, 3, 4], "person", True, "score"),
        ([1, 2, 3, 4], "person", math.inf, "score"),
    ],
)
def test_detection_non_valida(box, label, score, campo):
    with pytest.raises(SchemaValidationError) as exc:
        Detection(box, label, score)
    assert exc.value.field == campo


@pytest.mark.parametrize(
    ("dati", "campo"),
    [
        ({"box": [1, 2, 3, 4], "label": "person"}, "score"),
        ({"box": [1, 2, 3, 4], "label": "person", "score": 0.1, "extra": 1}, "extra"),
    ],
)
def test_detection_from_dict_campi_mancanti_o_in_piu(dati, campo):
    with pytest.raises(SchemaValidationError) as exc:
        Detection.from_dict(dati)
    assert exc.value.field == campo


# --- Sample ---------------------------------------------------------------------------------


def test_sample_valido():
    img = np.zeros((4, 6, 3), dtype=np.uint8)
    sample = Sample("img-1", img, [Detection([0, 0, 1, 1], "person", 1.0)])
    assert sample.image.shape == (4, 6, 3)


@pytest.mark.parametrize(
    ("image_id", "image", "gt", "campo"),
    [
        ("", np.zeros((4, 6, 3), np.uint8), [], "image_id"),
        ("img", [[0]], [], "image"),
        ("img", np.zeros((4, 6, 3), np.float32), [], "image"),
        ("img", np.zeros((4, 6), np.uint8), [], "image"),
        ("img", np.zeros((4, 6, 4), np.uint8), [], "image"),
        ("img", np.zeros((0, 6, 3), np.uint8), [], "image"),
        ("img", np.zeros((4, 6, 3), np.uint8), [{"box": [0, 0, 1, 1]}], "ground_truth[0]"),
        ("img", np.zeros((4, 6, 3), np.uint8), None, "ground_truth"),
    ],
)
def test_sample_non_valido(image_id, image, gt, campo):
    with pytest.raises(SchemaValidationError) as exc:
        Sample(image_id, image, gt)
    assert exc.value.field == campo


# --- MetricResult ---------------------------------------------------------------------------


def test_metric_result_valido_e_andata_ritorno():
    res = MetricResult("mAP@.50", "torchmetrics", 1)
    assert res.value == 1.0
    assert MetricResult.from_dict(res.to_dict()) == res


@pytest.mark.parametrize(
    ("name", "library", "value", "campo"),
    [
        ("", "torchmetrics", 0.1, "name"),
        ("mAP@.50", " ", 0.1, "library"),
        ("mAP@.50", "torchmetrics", math.nan, "value"),
        ("mAP@.50", "torchmetrics", "0.1", "value"),
        ("mAP@.50", "torchmetrics", None, "value"),
    ],
)
def test_metric_result_non_valido(name, library, value, campo):
    with pytest.raises(SchemaValidationError) as exc:
        MetricResult(name, library, value)
    assert exc.value.field == campo


# --- RunMetadata ----------------------------------------------------------------------------


def test_run_metadata_contiene_i_campi_di_rnf3_e_rnf6(meta):
    richiesti = {
        # RNF3: equità del confronto
        "input_resolution", "runtime", "image_decoding", "warmup_iterations",
        # RNF6: tracciabilità
        "seed", "commit", "dataset_license", "library_versions", "network_version",
        "dataset_version",
    }
    assert richiesti <= set(RunMetadata.field_names())
    assert RunMetadata.from_dict(meta.to_dict()) == meta


@pytest.mark.parametrize(
    ("modifica", "campo"),
    [
        ({"seed": -1}, "seed"),
        ({"seed": 1.0}, "seed"),
        ({"seed": True}, "seed"),
        ({"warmup_iterations": "3"}, "warmup_iterations"),
        ({"commit": ""}, "commit"),
        ({"runtime": None}, "runtime"),
        ({"library_versions": {}}, "library_versions"),
        ({"library_versions": {"torch": 2}}, "library_versions.torch"),
    ],
)
def test_run_metadata_non_valido(modifica, campo):
    with pytest.raises(SchemaValidationError) as exc:
        metadati(**modifica)
    assert exc.value.field == campo


def test_run_metadata_from_dict_campo_mancante(meta):
    dati = meta.to_dict()
    del dati["image_decoding"]
    with pytest.raises(SchemaValidationError) as exc:
        RunMetadata.from_dict(dati)
    assert exc.value.field == "image_decoding"


# --- Condizioni -----------------------------------------------------------------------------


def test_normalize_perturbations_accetta_coppie_e_dizionari():
    attese = (("rain", 3), ("motion_blur", 2))
    assert normalize_perturbations([("rain", 3), ("motion_blur", 2)]) == attese
    assert normalize_perturbations(
        [{"name": "rain", "severity": 3}, {"name": "motion_blur", "severity": 2}]
    ) == attese
    assert normalize_perturbations([]) == ()


@pytest.mark.parametrize(
    ("valore", "campo"),
    [
        ([("fog", 0)], "perturbations[0].severity"),
        ([("fog", 6)], "perturbations[0].severity"),
        ([("fog", 2.0)], "perturbations[0].severity"),
        ([("", 2)], "perturbations[0].name"),
        ([{"name": "fog"}], "perturbations[0].severity"),
        (["fog"], "perturbations[0]"),
        ("fog", "perturbations"),
    ],
)
def test_normalize_perturbations_non_valide(valore, campo):
    with pytest.raises(SchemaValidationError) as exc:
        normalize_perturbations(valore)
    assert exc.value.field == campo


def test_condition_label():
    assert condition_label(()) == "clean"
    assert condition_label((("rain", 3), ("motion_blur", 2))) == "rain@3+motion_blur@2"
