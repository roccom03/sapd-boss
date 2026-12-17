"""Riproducibilità (RNF1): due esecuzioni della stessa configurazione danno file identici."""

import pytest

from boss_bench.application.cli import run_experiments
from tests.unit.application.finti import RADICE, componenti, yaml_esperimento


def _due_volte(tmp_path, **kwargs):
    risultati = []
    for volta in ("prima", "seconda"):
        cartella = tmp_path / volta
        cartella.mkdir()
        records = run_experiments(yaml_esperimento(cartella, cartella / "out", **kwargs), RADICE, **_comp(kwargs))
        risultati.append(([(cartella / "out" / f"{r.run_id}.jsonl").read_bytes() for r in records], records))
    return risultati


def _comp(kwargs):
    return {} if kwargs.get("_veri") else {"components": componenti()}


def test_stessa_configurazione_stessi_file(tmp_path):
    (file_a, rec_a), (file_b, rec_b) = _due_volte(tmp_path)
    assert file_a == file_b
    assert [(r.config_hash, r.commit, r.library_versions) for r in rec_a] == [
        (r.config_hash, r.commit, r.library_versions) for r in rec_b
    ]


def test_seme_diverso_file_diversi(tmp_path):
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()
    (file_a, _), _ = _due_volte(tmp_path / "a")
    (file_b, _), _ = _due_volte(tmp_path / "b", seed=8)
    assert file_a != file_b


PESI = RADICE / "weights" / "yolov8n.pt"
EXDARK = RADICE / "data" / "exdark" / "ExDark"


@pytest.mark.skipif(not (PESI.is_file() and EXDARK.is_dir()), reason="servono i pesi di YOLOv8n ed ExDark estratto")
def test_yolov8n_su_exdark_vero(tmp_path):
    """Rete e dati veri: due esecuzioni su 2 immagini del test di ExDark danno gli stessi byte."""
    risultati = []
    for volta in ("prima", "seconda"):
        cartella = tmp_path / volta
        cartella.mkdir()
        config = yaml_esperimento(
            cartella, cartella / "out", networks=["yolov8n"], datasets=["exdark_test"],
            metrics=[], perturbations=[], max_images=2, warmup_iterations=1,
        )
        (record,) = run_experiments(config, RADICE)
        risultati.append((cartella / "out" / f"{record.run_id}.jsonl").read_bytes())
    assert risultati[0] == risultati[1]
    assert risultati[0].count(b'"record":"prediction"') == 2
