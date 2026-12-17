"""Test della tabella delle classi: corrispondenze, esclusioni ed errori espliciti (RNF8)."""

from pathlib import Path

import pytest
import yaml
from torchvision.models.detection import FasterRCNN_MobileNet_V3_Large_320_FPN_Weights

import ultralytics
from boss_bench.data import ClassMap, UnmappedClassError

CLASS_MAPS = Path(__file__).resolve().parents[3] / "configs" / "class_maps"


@pytest.fixture
def cmap() -> ClassMap:
    return ClassMap({"exdark": {"People": "person", "Bicycle": "bicycle", "Boat": None}})


def test_to_common_converte(cmap):
    assert cmap.to_common("exdark", "People") == "person"
    assert cmap.to_common("exdark", "Bicycle") == "bicycle"


def test_to_common_classe_esclusa_restituisce_none(cmap):
    assert cmap.to_common("exdark", "Boat") is None


def test_classe_non_mappata_errore_esplicito(cmap):
    with pytest.raises(UnmappedClassError) as info:
        cmap.to_common("exdark", "Giraffe")
    assert info.value.source == "exdark"
    assert info.value.label == "Giraffe"
    assert "Giraffe" in str(info.value)


def test_sorgente_sconosciuta_errore_esplicito(cmap):
    with pytest.raises(UnmappedClassError, match="nessuna tabella"):
        cmap.to_common("acdc", "car")


def test_sources_e_labels(cmap):
    assert cmap.sources == ("exdark",)
    assert cmap.labels("exdark") == ("People", "Bicycle", "Boat")


@pytest.mark.parametrize(
    "tabelle",
    [
        {"exdark": {}},
        {"exdark": {"People": ""}},
        {"exdark": {"People": 3}},
        {"exdark": {"": "person"}},
        {"": {"People": "person"}},
    ],
)
def test_tabelle_non_valide(tabelle):
    with pytest.raises(ValueError):
        ClassMap(tabelle)


def _scrivi(cartella: Path, nome: str, contenuto) -> None:
    (cartella / f"{nome}.yaml").write_text(yaml.safe_dump(contenuto), encoding="utf-8")


def test_from_directory(tmp_path):
    _scrivi(tmp_path, "exdark", {"source": "exdark", "classes": {"People": "person", "Boat": None}})
    cmap = ClassMap.from_directory(tmp_path)
    assert cmap.to_common("exdark", "People") == "person"
    assert cmap.to_common("exdark", "Boat") is None


def test_from_directory_cartella_mancante(tmp_path):
    with pytest.raises(FileNotFoundError):
        ClassMap.from_directory(tmp_path / "non_esiste")


def test_from_directory_senza_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        ClassMap.from_directory(tmp_path)


def test_from_directory_chiavi_errate(tmp_path):
    _scrivi(tmp_path, "exdark", {"source": "exdark", "classi": {"People": "person"}})
    with pytest.raises(ValueError, match="source"):
        ClassMap.from_directory(tmp_path)


def test_from_directory_source_diverso_dal_file(tmp_path):
    _scrivi(tmp_path, "exdark", {"source": "coco", "classes": {"People": "person"}})
    with pytest.raises(ValueError, match="coincidere"):
        ClassMap.from_directory(tmp_path)


def test_tabella_coco_copre_le_classi_delle_reti():
    """Ogni etichetta che torchvision o Ultralytics può produrre è nella tabella coco."""
    cmap = ClassMap.from_directory(CLASS_MAPS)
    torchvision_names = FasterRCNN_MobileNet_V3_Large_320_FPN_Weights.COCO_V1.meta["categories"]
    coco_yaml = Path(ultralytics.__file__).parent / "cfg" / "datasets" / "coco.yaml"
    ultralytics_names = yaml.safe_load(coco_yaml.read_text(encoding="utf-8"))["names"].values()
    for name in set(torchvision_names) - {"__background__"} | set(ultralytics_names):
        common = cmap.to_common("coco", name)
        assert common == (None if name == "N/A" else name)
