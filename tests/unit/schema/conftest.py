"""Oggetti comuni ai test dello schema. Tutti i valori sono fittizi."""

from pathlib import Path

import pytest

from boss_bench.schema import RunMetadata

DATI = Path(__file__).parent / "dati"
ESEMPIO_VALIDO = DATI / "esempio_valido.jsonl"


def metadati(**modifiche) -> RunMetadata:
    """Metadati completi e fittizi; ``modifiche`` sostituisce singoli campi."""
    campi = {
        "run_id": "run-1",
        "network": "rete-fittizia",
        "network_version": "v0",
        "dataset": "dataset-fittizio",
        "dataset_version": "v0",
        "dataset_license": "licenza-fittizia",
        "input_resolution": "640x640 letterbox",
        "runtime": "runtime-fittizio",
        "image_decoding": "PIL RGB uint8",
        "warmup_iterations": 3,
        "seed": 42,
        "commit": "abc1234",
        "library_versions": {"numpy": "0.0.0"},
    }
    campi.update(modifiche)
    return RunMetadata(**campi)


@pytest.fixture
def meta() -> RunMetadata:
    """Metadati validi di un'esecuzione fittizia."""
    return metadati()


@pytest.fixture
def righe_esempio() -> list[str]:
    """Righe del file d'esempio valido, senza fine riga."""
    return ESEMPIO_VALIDO.read_text(encoding="utf-8").splitlines()
