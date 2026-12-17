"""Test della configurazione degli esperimenti (ExperimentConfig, lettura del YAML)."""

import pytest

from boss_bench.application import ConfigError, ExperimentConfig, config_hash, parse_conditions, read_experiments
from boss_bench.application.config import parse_experiments

BASE = {"seed": 0, "networks": ["a", "b"], "datasets": ["x", "y"]}


def test_espansione_reti_per_dataset_e_valori_predefiniti():
    configs = parse_experiments(BASE)
    assert [(c.network, c.dataset) for c in configs] == [("a", "x"), ("a", "y"), ("b", "x"), ("b", "y")]
    c = configs[0]
    assert (c.metrics, c.perturbations, c.output_dir, c.max_images, c.warmup_iterations, c.device) == (
        (), (), "results", None, 0, "cpu",
    )
    assert c.run_id == "a__x"
    assert c.conditions == ((),)


def test_condizioni_singole_e_composte():
    condizioni = parse_conditions([
        {"name": "fog", "severities": [1, 3]},
        {"compose": [{"name": "rain", "severity": 3}, {"name": "motion_blur", "severity": 2}]},
    ])
    assert condizioni == ((("fog", 1),), (("fog", 3),), (("rain", 3), ("motion_blur", 2)))


@pytest.mark.parametrize(
    "voci, messaggio",
    [
        ({"name": "fog"}, "attesa una lista"),
        ([{"name": "fog"}], "oppure"),
        ([{"name": "fog", "severities": []}], "non vuota"),
        ([{"name": "fog", "severities": [6]}], "intervallo"),
        ([{"name": "fog", "severities": [1, 1]}], "ripetuta"),
        ([{"compose": [{"name": "rain", "severity": 1}]}], "almeno due"),
        ([{"name": "fog", "severities": [1], "extra": 0}], "oppure"),
    ],
)
def test_condizioni_non_valide(voci, messaggio):
    with pytest.raises(ConfigError, match=messaggio):
        parse_conditions(voci)


@pytest.mark.parametrize(
    "modifica, messaggio",
    [
        ({"seed": -1}, "seed"),
        ({"seed": True}, "seed"),
        ({"networks": []}, "networks"),
        ({"networks": ["a", "a"]}, "ripetuti"),
        ({"datasets": "x"}, "datasets"),
        ({"metrics": [""]}, "metrics"),
        ({"max_images": 0}, "max_images"),
        ({"warmup_iterations": -2}, "warmup_iterations"),
        ({"device": ""}, "device"),
        ({"altro": 1}, "sconosciute"),
    ],
)
def test_valori_non_validi(modifica, messaggio):
    with pytest.raises(ConfigError, match=messaggio):
        parse_experiments({**BASE, **modifica})


def test_chiavi_mancanti_e_tipo():
    with pytest.raises(ConfigError, match="mancano"):
        parse_experiments({"seed": 0})
    with pytest.raises(ConfigError, match="dizionario"):
        parse_experiments([1, 2])


def test_hash_stabile_e_sensibile():
    a = ExperimentConfig(network="n", dataset="d", perturbations=((("fog", 1),),), seed=0)
    b = ExperimentConfig(network="n", dataset="d", perturbations=((("fog", 1),),), seed=0)
    c = ExperimentConfig(network="n", dataset="d", perturbations=((("fog", 1),),), seed=1)
    assert a.hash() == b.hash() != c.hash()
    assert a.hash() == ExperimentConfig(network="n", dataset="d", perturbations=((('fog', 1),),), seed=0, output_dir="altrove").hash()
    assert config_hash({"x": 1, "y": 2}) == config_hash({"y": 2, "x": 1})
    assert a.to_dict()["perturbations"] == [[{"name": "fog", "severity": 1}]]


def test_lettura_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_experiments(tmp_path / "manca.yaml")
    (tmp_path / "rotto.yaml").write_text("seed: [", encoding="utf-8")
    with pytest.raises(ConfigError, match="YAML non valido"):
        read_experiments(tmp_path / "rotto.yaml")
    (tmp_path / "ok.yaml").write_text("seed: 1\nnetworks: [n]\ndatasets: [d]\n", encoding="utf-8")
    assert read_experiments(tmp_path / "ok.yaml")[0].seed == 1


def test_esempio_del_repository_valido():
    from .finti import RADICE

    configs = read_experiments(RADICE / "configs" / "experiments" / "esempio_exdark.yaml")
    assert {c.dataset for c in configs} == {"exdark_test"}
