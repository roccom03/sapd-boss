"""Test di ``scripts/tabelle_validazione.py`` su intervalli costruiti a mano."""

import importlib.util
import json
from pathlib import Path

import pytest

RADICE = Path(__file__).resolve().parents[2]


def _script():
    spec = importlib.util.spec_from_file_location("tabelle_validazione", RADICE / "scripts" / "tabelle_validazione.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def _record(statistica, rete, rif, conf, valore, basso, alto, tipo="appaiato"):
    return {"tipo": tipo, "statistica": statistica, "rete": rete,
            "riferimento": {"dataset": rif[0], "condizione": rif[1]},
            "confronto": {"dataset": conf[0], "condizione": conf[1]},
            "value": valore, "low": basso, "high": alto}


def test_cella_grassetto_solo_se_l_intervallo_esclude_lo_zero():
    m = _script()
    assert m.cella({"value": 0.34, "low": 0.14, "high": 0.54}, 100, 0) == "\\textbf{+34 [+14; +54]}"
    assert m.cella({"value": 0.21, "low": -0.04, "high": 0.44}, 100, 0) == "+21 [$-$4; +44]"
    # significativo per poco: il grassetto si decide sul valore vero, non su quello arrotondato
    assert m.cella({"value": 0.13, "low": 0.0007, "high": 0.26}, 100, 0) == "\\textbf{+13 [0; +26]}"
    # lo zero non ha segno, nemmeno se viene da un numero negativo piccolo
    assert m.cella({"value": -0.004, "low": -0.02, "high": 0.01}, 100, 0) == "0 [$-$2; +1]"
    assert m.cella({"value": -0.55, "low": -0.6, "high": -0.5}, 100, 1) == "\\textbf{$-$55{,}0 [$-$60{,}0; $-$50{,}0]}"


def test_indice_ignora_i_valori_e_rifiuta_confronti_incoerenti():
    m = _script()
    a = _record("s", "r", ("d", "clean"), ("d", "fog@5"), 0.1, 0.0, 0.2)
    valore = {**a, "tipo": "valore"}
    indice = m.indice([a, valore, dict(a)])
    assert list(indice) == [("s", "r", "d", "clean", "d", "fog@5")]
    with pytest.raises(ValueError, match="valori diversi"):
        m.indice([a, {**a, "value": 0.3}])
    with pytest.raises(KeyError, match="manca l'intervallo"):
        m.cerca(indice, "s", "altra", ("d", "clean"), ("d", "fog@5"))


def test_tabelle_complete_su_una_cartella(tmp_path):
    m = _script()
    righe = []
    for _, coppie in m.CONFRONTI_REALI:
        for rif, conf, _ in coppie:
            tipo = "indipendente" if rif.startswith("bdd100k") else "appaiato"
            for rete in m.RETI:
                for statistica in (m.MAP, m.MANCATI):
                    righe.append(_record(statistica, rete, (rif, "clean"), (conf, "clean"), 0.1, 0.05, 0.15, tipo))
    for dataset, _ in m.SERIE_SINTETICHE.values():
        for nome in m.PERTURBAZIONI:
            for rete in m.RETI:
                righe.append(_record(m.MAP, rete, (dataset, "clean"), (dataset, f"{nome}@5"), 0.5, 0.4, 0.6))
    cartella = tmp_path / "results" / "intervalli"
    cartella.mkdir(parents=True)
    (cartella / "tutto.jsonl").write_text("\n".join(json.dumps(r) for r in righe) + "\n", encoding="utf-8")

    scritti = m.main(["--root", str(tmp_path), "--uscita", str(tmp_path / "tabelle")])

    assert [p.name for p in scritti] == ["validazione_mancati_reali.tex", "validazione_map_reali.tex",
                                         "validazione_sintetiche.tex"]
    mappa = scritti[1].read_text(encoding="utf-8")
    assert "\\label{tab:val-map-reali}" in mappa and "% Comando:" in mappa
    assert "notte serena (punti)" in mappa and "nebbia (\\%)" in mappa
    assert scritti[2].read_text(encoding="utf-8").count("\\textbf{+50 [+40; +60]}") == 2 * 7 * 4


def test_cartella_vuota(tmp_path):
    with pytest.raises(FileNotFoundError, match="nessun file"):
        _script().leggi_intervalli(tmp_path)
