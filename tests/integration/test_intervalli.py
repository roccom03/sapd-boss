"""Test di ``scripts/intervalli.py`` su dati costruiti a mano."""

import importlib.util
import json
from pathlib import Path

import pytest

from boss_bench.domain.metrics import MissRateLarge
from boss_bench.output.bootstrap import ap50, match_image
from boss_bench.schema import Detection

RADICE = Path(__file__).resolve().parents[2]
OPZIONI = {"resamples": 50, "seed": 0, "level": 0.95}

GRANDE = (0.0, 0.0, 200.0, 100.0)  # 20000 px², oltre 96²
GRANDE_2 = (300.0, 0.0, 500.0, 100.0)
PICCOLO = (600.0, 0.0, 610.0, 10.0)


def _script():
    spec = importlib.util.spec_from_file_location("intervalli", RADICE / "scripts" / "intervalli.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def gt(box, label="car"):
    return Detection(box, label, 1.0)


def det(box, score, label="car"):
    return Detection(box, label, score)


def _riga(image_id, condizione, rilevamenti):
    return json.dumps({
        "schema": "boss.perception/0.1", "record": "prediction", "run_id": "rete__ds", "image_id": image_id,
        "perturbations": [{"name": n, "severity": s} for n, s in condizione],
        "detections": [{"box": list(d.box), "label": d.label, "score": d.score} for d in rilevamenti],
    })


VERITA = {"a": [gt(GRANDE), gt(PICCOLO)], "b": [gt(GRANDE), gt(GRANDE_2)]}
RIGHE = [
    json.dumps({"schema": "boss.perception/0.1", "record": "run", "run_id": "rete__ds"}),
    _riga("a", [], [det(GRANDE, 0.9), det(PICCOLO, 0.8), det(GRANDE_2, 0.95, label="person")]),
    _riga("b", [], [det(GRANDE, 0.9), det(GRANDE_2, 0.6)]),
    _riga("a", [("fog", 5)], [det(GRANDE, 0.2)]),
    _riga("b", [("fog", 5)], [det(GRANDE_2, 0.7)]),
]


def test_registro_tiene_l_ultima_esecuzione(tmp_path):
    s = _script()
    registro = tmp_path / "run_log.jsonl"
    comune = {"run_id": "r", "config": {"dataset": "d", "network": "n"}}
    registro.write_text("\n".join(json.dumps({**comune, "results_path": p, "commit": c})
                                  for p, c in (("x.jsonl", "c1"), ("y.jsonl", "c2"), ("x.jsonl", "c3"))) + "\n")
    letti = s.leggi_registro(registro)
    assert list(letti) == ["x.jsonl", "y.jsonl"] and letti["x.jsonl"]["commit"] == "c3"
    registro.write_text(json.dumps({"results_path": "x.jsonl", "run_id": "r", "commit": "c", "config": {}}) + "\n")
    with pytest.raises(ValueError, match="config.dataset"):
        s.leggi_registro(registro)


def test_configurazione_controllata(tmp_path):
    s = _script()
    conf = s.leggi_configurazione(RADICE / "configs" / "intervalli.yaml")
    assert set(conf["statistics"]) <= set(s.STATISTICHE) and conf["paired"] and conf["independent"]
    sbagliata = tmp_path / "c.yaml"
    base = "resamples: 10\nseed: 0\nlevel: 0.95\n"
    sbagliata.write_text(base + "statistics: [map99]\npaired: []\nindependent: []\n")
    with pytest.raises(ValueError, match="statistiche sconosciute"):
        s.leggi_configurazione(sbagliata)
    # Un refuso nel nome di una chiave non deve far sparire i confronti senza messaggio.
    sbagliata.write_text(base + "statistics: [map50]\npaired: []\nindipendent: []\n")
    with pytest.raises(ValueError, match="mancano \\['independent'\\]"):
        s.leggi_configurazione(sbagliata)
    sbagliata.write_text(base + "statistics: [map50]\npaired: []\nindependent: []\nindipendent: []\n")
    with pytest.raises(ValueError, match="chiavi sconosciute \\['indipendent'\\]"):
        s.leggi_configurazione(sbagliata)
    sbagliata.write_text(base + "statistics: [map50]\npaired:\nindependent: []\n")
    assert s.leggi_configurazione(sbagliata)["paired"] == []
    sbagliata.write_text("- una lista\n")
    with pytest.raises(ValueError, match="atteso un dizionario"):
        s.leggi_configurazione(sbagliata)


def test_mancati_per_immagine_come_missrate():
    """La somma dei conteggi per immagine dà la stessa quota di MissRateLarge."""
    s = _script()
    stat = s.StatisticaMancati()
    preds = [[det(GRANDE, 0.9), det((0.0, 0.0, 95.0, 95.0), 0.9)], [det(GRANDE_2, 0.2)], []]
    truth = [[gt(GRANDE), gt(PICCOLO)], [gt(GRANDE_2)], [gt((0.0, 0.0, 100.0, 100.0))]]
    conteggi = [stat.per_immagine(p, g) for p, g in zip(preds, truth)]
    assert conteggi == [(0, 1), (1, 1), (1, 1)]
    mancati, totale = map(sum, zip(*conteggi))
    assert mancati / totale == pytest.approx(MissRateLarge().compute(preds, truth).value)
    assert stat.valore(conteggi, **OPZIONI).value == pytest.approx(2 / 3)
    with pytest.raises(ValueError, match="non è definita"):
        stat.valore([(0, 0)], **OPZIONI)


def test_abbina_scarta_le_classi_non_annotate_e_controlla_le_immagini():
    s = _script()
    statistiche = {k: s.STATISTICHE[k]() for k in ("map50", "miss_rate_large")}
    abb = s.abbina(iter(RIGHE), VERITA, frozenset({"car"}), statistiche, "prova")
    assert set(abb["map50"]) == {"clean", "fog@5"}
    # la persona non annotata non conta come falso positivo: AP pulita = 1
    assert ap50(list(abb["map50"]["clean"].values())) == pytest.approx(1.0)
    attesa = match_image([det(GRANDE, 0.9), det(PICCOLO, 0.8)], VERITA["a"])
    trovata = abb["map50"]["clean"]["a"]
    assert trovata.n_ground_truth == attesa.n_ground_truth
    for campo in ("scores", "true_positive"):
        a, b = getattr(trovata, campo), getattr(attesa, campo)
        assert a.keys() == b.keys() and all((a[k] == b[k]).all() for k in a)
    assert abb["miss_rate_large"]["fog@5"] == {"a": (1, 1), "b": (1, 2)}
    with pytest.raises(ValueError, match="non è nel dataset"):
        s.abbina(iter(RIGHE), {"a": VERITA["a"]}, frozenset({"car"}), statistiche, "prova")
    with pytest.raises(ValueError, match="ha 1 immagini"):
        s.abbina(iter(RIGHE[:4]), VERITA, frozenset({"car"}), statistiche, "prova")


def test_intervalli_di_un_esecuzione():
    s = _script()
    statistiche = {k: s.STATISTICHE[k]() for k in ("map50", "miss_rate_large")}
    abb = s.abbina(iter(RIGHE), VERITA, frozenset({"car"}), statistiche, "prova")
    esecuzione = {"results_path": "results/serie/rete__ds.jsonl", "commit": "abc",
                  "config": {"network": "rete", "dataset": "ds"}}
    righe = s.intervalli_esecuzione(abb, statistiche, esecuzione, OPZIONI)
    tipi = [(r["statistica"], r["tipo"], r["confronto"]["condizione"]) for r in righe]
    mancati = MissRateLarge().name
    assert tipi == [("mAP@.50", "valore", "clean"), ("mAP@.50", "valore", "fog@5"), ("mAP@.50", "appaiato", "fog@5"),
                    (mancati, "valore", "clean"), (mancati, "valore", "fog@5"), (mancati, "appaiato", "fog@5")]
    aumento = righe[-1]
    # pulito: 0 mancati su 3; nebbia: 2 su 3
    assert aumento["value"] == pytest.approx(2 / 3) and aumento["misura"].startswith("aumento")
    assert aumento["fonti"] == ["results/serie/rete__ds.jsonl"] and aumento["commit"] == ["abc"]
    # campione: 2 immagini e 3 oggetti grandi in entrambe le condizioni (il piccolo non conta)
    grandi = {"immagini": 2, "oggetti_grandi": 3}
    assert aumento["campione"] == {"riferimento": grandi, "confronto": grandi}
    assert righe[0]["campione"] == {"immagini": 2}


def test_confronti_tra_dataset():
    s = _script()
    statistiche = {"miss_rate_large": s.STATISTICHE["miss_rate_large"]()}
    abb = s.abbina(iter(RIGHE[:3]), VERITA, frozenset({"car"}), statistiche, "rif")
    esecuzione = {"results_path": "r.jsonl", "commit": "c"}
    altre = {"miss_rate_large": {"clean": {"a": (1, 1), "b": (0, 2)}}}
    pulite = {("rete", "rif"): (abb, esecuzione), ("rete", "conf"): (altre, esecuzione),
              ("altra", "rif"): (abb, esecuzione)}
    conf = {"paired": [{"reference": "rif", "target": "conf"}], "independent": [{"reference": "rif", "target": "conf"}]}
    righe = s.intervalli_confronti(pulite, statistiche, conf, OPZIONI)
    # "altra" non ha il dataset di confronto: si salta
    assert [(r["rete"], r["tipo"]) for r in righe] == [("rete", "appaiato"), ("rete", "indipendente")]
    assert righe[0]["value"] == pytest.approx(1 / 3)
    assert righe[0]["campione"] == {"riferimento": {"immagini": 2, "oggetti_grandi": 3},
                                    "confronto": {"immagini": 2, "oggetti_grandi": 3}}
    diverse = {("rete", "rif"): (abb, esecuzione),
               ("rete", "conf"): ({"miss_rate_large": {"clean": {"a": (1, 1)}}}, esecuzione)}
    with pytest.raises(ValueError, match="non appaiate"):
        s.intervalli_confronti(diverse, statistiche, {"paired": conf["paired"], "independent": []}, OPZIONI)


def test_prova_ridotta_non_sovrascrive_gli_intervalli_veri(tmp_path):
    modulo = _script()
    prova = {"results/prova-50/reali/rete__ds.jsonl": {}}
    with pytest.raises(ValueError, match="prova ridotta"):
        modulo.controlla_uscita(prova, tmp_path / "results" / "intervalli", tmp_path)
    modulo.controlla_uscita(prova, tmp_path / "results" / "prova-50" / "intervalli", tmp_path)
    modulo.controlla_uscita({"results/reali/rete__ds.jsonl": {}}, tmp_path / "results" / "intervalli", tmp_path)
