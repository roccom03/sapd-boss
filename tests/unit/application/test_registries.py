"""Test dei registri a plug-in di dataset e reti (RNF4, RNF8)."""

import pytest

from boss_bench.application import DatasetRegistry, DetectorRegistry, PluginRegistry, UnknownComponentError
from boss_bench.application.commands import ComponentNotAvailableError, Components
from boss_bench.data.adapters import CocoAdapter, ExDarkAdapter
from boss_bench.domain.detectors import WeightsError

from .finti import CMAP, RADICE, DatasetFinto, componenti


def test_plugin_registry():
    registro = PluginRegistry("cosa")
    registro.register("b", int)
    registro.register("a", str)
    assert registro.names() == ["a", "b"]
    assert registro.get("a") is str
    with pytest.raises(ValueError, match="già registrato"):
        registro.register("a", float)
    with pytest.raises(ValueError, match="non valido"):
        registro.register(" ", float)
    with pytest.raises(ValueError, match="chiamabile"):
        registro.register("c", 3)
    with pytest.raises(UnknownComponentError, match="cosa 'z' sconosciuto"):
        registro.get("z")


def test_dataset_registrato_da_fuori_e_max_images():
    datasets = componenti().datasets
    assert isinstance(datasets.create("finto"), DatasetFinto)
    assert len(list(datasets.create("finto", max_images=2).samples())) == 2
    with pytest.raises(UnknownComponentError, match="non definito"):
        datasets.create("manca")


def test_dataset_percorsi_relativi_alla_radice(tmp_path):
    ricevuti = {}

    def fabbrica(**kwargs):
        ricevuti.update(kwargs)
        return "ok"

    registro = DatasetRegistry(
        {"d": {"adapter": "f", "images_root": "a/b", "annotations": "c.json", "split": "val", "weather": ["rainy"]}},
        CMAP, tmp_path,
    )
    registro.adapters.register("f", fabbrica)
    registro.create("d")
    assert ricevuti["images_root"] == tmp_path / "a" / "b"
    assert ricevuti["annotations"] == tmp_path / "c.json"
    assert (ricevuti["split"], ricevuti["weather"]) == ("val", ["rainy"])
    assert ricevuti["class_map"] is CMAP


def test_dataset_senza_adapter_o_con_tipo_ignoto():
    registro = DatasetRegistry({"d": {"root": "x"}, "e": {"adapter": "inesistente"}}, CMAP, RADICE)
    with pytest.raises(ValueError, match="adapter"):
        registro.create("d")
    with pytest.raises(UnknownComponentError, match="inesistente"):
        registro.create("e")
    assert {"coco", "homeobjects", "foggy_cityscapes", "bdd100k", "exdark"} <= set(registro.adapters.names())
    assert registro.adapters.get("coco") is CocoAdapter and registro.adapters.get("exdark") is ExDarkAdapter


def test_rete_registrata_da_fuori_ed_errori():
    reti = componenti().detectors
    assert reti.create("finta").network == "finta"
    with pytest.raises(UnknownComponentError, match="non definita"):
        reti.create("manca")
    incompleta = DetectorRegistry({"r": {"library": "torchvision"}}, CMAP, RADICE)
    with pytest.raises(ValueError, match="file"):
        incompleta.create("r")


def test_pesi_con_hash_sbagliato(tmp_path):
    (tmp_path / "pesi.pt").write_bytes(b"non sono pesi")
    reti = DetectorRegistry({"r": {"library": "ultralytics", "file": "pesi.pt", "sha256": "0" * 64}}, CMAP, tmp_path)
    with pytest.raises(WeightsError):
        reti.create("r")


def test_file_di_definizioni(tmp_path):
    with pytest.raises(FileNotFoundError):
        DatasetRegistry.from_file(tmp_path / "manca.yaml", CMAP, tmp_path)
    (tmp_path / "vuoto.yaml").write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="non vuoto"):
        DetectorRegistry.from_file(tmp_path / "vuoto.yaml", CMAP, tmp_path)
    (tmp_path / "lista.yaml").write_text("a: [1]\n", encoding="utf-8")
    with pytest.raises(ValueError, match="dizionario"):
        DatasetRegistry.from_file(tmp_path / "lista.yaml", CMAP, tmp_path)


def test_configurazione_del_repository():
    """Le definizioni vere: quattro reti e i dataset del banco, con tabelle coerenti."""
    componenti_veri = Components.from_directory(RADICE)
    assert componenti_veri.detectors.names() == ["faster_rcnn", "ssdlite", "yolo11n", "yolov8n"]
    assert {"coco_val2017", "homeobjects_val", "exdark_test", "bdd100k_rainy", "foggy_cityscapes_beta0.02"} <= set(
        componenti_veri.datasets.names()
    )
    for nome in componenti_veri.datasets.names():
        assert componenti_veri.datasets.definitions[nome]["adapter"] in componenti_veri.datasets.adapters.names()


def test_from_directory_collega_perturbazioni_e_metriche_del_dominio():
    """Senza parametri, i registri sono quelli del livello di dominio."""
    from boss_bench.domain import metrics, perturbations
    from boss_bench.domain.evaluation import Evaluator

    comp = Components.from_directory(RADICE)
    assert comp.perturbations is perturbations.REGISTRY
    assert comp.metrics is metrics.REGISTRY
    assert comp.evaluator_factory is Evaluator
    valutatore = comp.evaluator(["map50", "map50_95", "ece", "recall_small"])
    assert [m.name for m in valutatore.metrics] == [
        "mAP@.50", "mAP@[.5:.95]", "ECE[10 bin, IoU>=0.50]", "AR@[.5:.95]_small"
    ]
    catena = comp.perturbation((("rain", 3), ("motion_blur", 2)), seed=0)
    assert type(catena).__name__ == "MotionBlur" and type(catena.inner).__name__ == "Rain"


def test_from_directory_registri_sostituiti_o_scollegati():
    comp = Components.from_directory(RADICE, perturbations=None, metrics=None, evaluator_factory=None)
    with pytest.raises(ComponentNotAvailableError, match="perturbazioni"):
        comp.perturbation((("rain", 1),), seed=0)
    with pytest.raises(ComponentNotAvailableError, match="metriche"):
        comp.evaluator(["map50"])
    with pytest.raises(TypeError, match="sconosciuti"):
        Components.from_directory(RADICE, metriche=None)


def test_exdark_diviso_per_tipo_di_illuminazione():
    """Un dataset per ognuno dei dieci tipi di luce di ExDark, tutti sul test del paper."""
    from boss_bench.data.adapters.exdark import EXDARK_LIGHTING

    definizioni = Components.from_directory(RADICE).datasets.definitions
    for luce in EXDARK_LIGHTING:
        voce = definizioni[f"exdark_test_{luce}"]
        assert (voce["adapter"], voce["split"], voce["lighting"]) == ("exdark", "test", [luce])


def test_bdd100k_con_un_fattore_alla_volta():
    """Riferimento di giorno sereno e tre sottoinsiemi che cambiano una sola condizione."""
    definizioni = Components.from_directory(RADICE).datasets.definitions
    attesi = {
        "bdd100k_clear_day": (["clear"], ["daytime"]),
        "bdd100k_rainy_day": (["rainy"], ["daytime"]),
        "bdd100k_snowy_day": (["snowy"], ["daytime"]),
        "bdd100k_clear_night": (["clear"], ["night"]),
    }
    for nome, (tempo, ora) in attesi.items():
        voce = definizioni[nome]
        assert (voce["adapter"], voce["weather"], voce["time_of_day"]) == ("bdd100k", tempo, ora)
