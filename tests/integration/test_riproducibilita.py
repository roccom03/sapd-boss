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


def _immagine() -> "np.ndarray":
    """Immagine 64x48 a gradiente, uguale a ogni chiamata."""
    import numpy as np

    y, x = np.mgrid[0:48, 0:64]
    return np.stack([x * 4, y * 5, (x + y) * 2], axis=-1).astype(np.uint8)


def _perturbata(nome: str, intensita: int, seme: int, immagine_id: str = "img-1") -> bytes:
    from boss_bench.application.pipeline import image_rng
    from boss_bench.domain.perturbations import REGISTRY

    condizione = ((nome, intensita),)
    perturbazione = REGISTRY.build([{"name": nome, "severity": intensita}], seed=seme)
    return perturbazione.apply(_immagine(), image_rng(seme, condizione, immagine_id)).tobytes()


def _tutte():
    from boss_bench.domain.perturbations import REGISTRY

    return [(nome, intensita) for nome in REGISTRY.names() for intensita in range(1, 6)]


@pytest.mark.parametrize(("nome", "intensita"), _tutte())
def test_perturbazione_vera_stesse_immagini(nome, intensita):
    """RNF1: ogni perturbazione del dominio, a ogni intensità, dà gli stessi byte con lo stesso seme."""
    import hashlib

    prima = hashlib.sha256(_perturbata(nome, intensita, 0)).hexdigest()
    seconda = hashlib.sha256(_perturbata(nome, intensita, 0)).hexdigest()
    assert prima == seconda
    assert _perturbata(nome, intensita, 0) != _immagine().tobytes()


def test_perturbazioni_casuali_cambiano_con_il_seme():
    """Pioggia e rumore dipendono dal seme e dall'immagine, non solo dalla condizione."""
    for nome in ("rain", "gaussian_noise"):
        assert _perturbata(nome, 3, 0) != _perturbata(nome, 3, 1)
        assert _perturbata(nome, 3, 0) != _perturbata(nome, 3, 0, "img-2")


def test_stato_casuale_globale_non_cambia():
    """Le perturbazioni di imagecorruptions rimettono a posto lo stato globale di NumPy."""
    import numpy as np

    np.random.seed(123)
    atteso = np.random.random()
    np.random.seed(123)
    for nome, intensita in _tutte():
        _perturbata(nome, intensita, 0)
    assert np.random.random() == atteso


@pytest.mark.skipif(not (PESI.is_file() and EXDARK.is_dir()), reason="servono i pesi di YOLOv8n ed ExDark estratto")
def test_yolov8n_perturbata_con_metriche_su_exdark_vero(tmp_path):
    """RNF1 per intero: rete, perturbazioni e metriche vere danno gli stessi byte due volte."""
    risultati = []
    for volta in ("prima", "seconda"):
        cartella = tmp_path / volta
        cartella.mkdir()
        config = yaml_esperimento(
            cartella, cartella / "out", networks=["yolov8n"], datasets=["exdark_test"],
            metrics=["map50", "map50_95"],
            perturbations=[{"name": "rain", "severities": [3]}, {"name": "gaussian_noise", "severities": [2]}],
            max_images=2, warmup_iterations=1,
        )
        (record,) = run_experiments(config, RADICE)
        risultati.append((cartella / "out" / f"{record.run_id}.jsonl").read_bytes())
    assert risultati[0] == risultati[1]
    assert risultati[0].count(b'"record":"prediction"') == 6
    assert risultati[0].count(b'"record":"metric"') == 6


def test_perturbazioni_uguali_in_un_altro_processo():
    """RNF1: un processo Python nuovo produce gli stessi byte per ogni perturbazione e intensità.

    Esclude stati nascosti del processo (semi globali, cache) che due chiamate nello stesso
    processo non vedrebbero.
    """
    import hashlib
    import json
    import subprocess
    import sys

    codice = (
        "import hashlib, json\n"
        "from tests.integration.test_riproducibilita import _perturbata, _tutte\n"
        "print(json.dumps([hashlib.sha256(_perturbata(n, i, 0)).hexdigest() for n, i in _tutte()]))\n"
    )
    fatto = subprocess.run(
        [sys.executable, "-W", "ignore", "-c", codice], cwd=RADICE, capture_output=True, text=True, check=True
    )
    altro_processo = json.loads(fatto.stdout.strip().splitlines()[-1])
    questo_processo = [hashlib.sha256(_perturbata(n, i, 0)).hexdigest() for n, i in _tutte()]
    assert altro_processo == questo_processo
