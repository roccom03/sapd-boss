"""Test di ``scripts/tabelle_conclusioni.py``: segno della variazione e tabelle allineate a ``results/``."""

import importlib.util
from pathlib import Path

import pytest

RADICE = Path(__file__).resolve().parents[2]
TABELLE = RADICE / "docs" / "latex" / "tabelle"


def _script():
    spec = importlib.util.spec_from_file_location("tabelle_conclusioni", RADICE / "scripts" / "tabelle_conclusioni.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def test_variazione_negativa_quando_la_rete_peggiora():
    modulo = _script()
    assert modulo.variazione(0.17, 0.19) == "$-$11\\%"
    assert modulo.variazione(0.28, 0.20) == "+40\\%"
    assert modulo.variazione(0.20, 0.20) == "+0\\%"


def test_cella_con_e_senza_riferimento():
    modulo = _script()
    valori = {("rete", "ds", ()): 0.5, ("rete", "rif", ()): 0.625}
    assert modulo.cella(valori, ("rete", "ds", ())) == "0,500"
    assert modulo.cella(valori, ("rete", "ds", ()), ("rete", "rif", ())) == "0,500 ($-$20\\%)"
    with pytest.raises(KeyError, match="manca mAP"):
        modulo.cella(valori, ("rete", "altro", ()))
    with pytest.raises(KeyError, match="riferimento"):
        modulo.cella(valori, ("rete", "ds", ()), ("rete", "altro", ()))


def test_tabelle_della_relazione_uguali_a_quelle_generate(tmp_path):
    """Le tabelle in ``docs/latex/tabelle`` sono quelle che lo script ricava oggi da ``results/`` (RNF6)."""
    scritti = _script().main(["--root", str(RADICE), "--uscita", str(tmp_path)])
    assert len(scritti) == 4
    for percorso in scritti:
        assert percorso.read_bytes() == (TABELLE / percorso.name).read_bytes(), percorso.name
