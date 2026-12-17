"""Test degli adattatori dei dataset con piccoli dataset finti scritti al volo."""

import json
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from boss_bench.data import ClassMap, UnmappedClassError
from boss_bench.data.adapters import (
    HOMEOBJECTS_CLASSES,
    CocoAdapter,
    HomeObjectsAdapter,
    YoloFormatAdapter,
    load_image,
)
from boss_bench.schema import GROUND_TRUTH_SCORE, SchemaValidationError

RADICE = Path(__file__).resolve().parents[3]


def _immagine(path: Path, larghezza=40, altezza=20, modo="RGB") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.new(modo, (larghezza, altezza)).save(path)


# --- load_image ---------------------------------------------------------------------------


@pytest.mark.parametrize("modo", ["RGB", "L", "RGBA", "P"])
def test_load_image_restituisce_rgb_uint8(tmp_path, modo):
    _immagine(tmp_path / "a.png", 7, 5, modo)
    immagine = load_image(tmp_path / "a.png")
    assert immagine.dtype == np.uint8
    assert immagine.shape == (5, 7, 3)


def test_load_image_rosso_resta_rosso(tmp_path):
    Image.new("RGB", (2, 2), (255, 0, 0)).save(tmp_path / "r.png")
    assert load_image(tmp_path / "r.png")[0, 0].tolist() == [255, 0, 0]


def test_load_image_mancante(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_image(tmp_path / "manca.png")


# --- CocoAdapter -------------------------------------------------------------------------


@pytest.fixture
def cmap_coco() -> ClassMap:
    return ClassMap({"coco": {"person": "person", "car": "car", "giraffe": None}})


def _coco(tmp_path, annotazioni=None, immagini=None, categorie=None):
    immagini = immagini or [
        {"id": 2, "file_name": "b.png"},
        {"id": 1, "file_name": "a.png"},
        {"id": 3, "file_name": "c.png"},
    ]
    for img in immagini:
        _immagine(tmp_path / "img" / img["file_name"])
    categorie = categorie or [
        {"id": 1, "name": "person"},
        {"id": 3, "name": "car"},
        {"id": 25, "name": "giraffe"},
    ]
    annotazioni = annotazioni if annotazioni is not None else [
        {"image_id": 1, "category_id": 1, "bbox": [1, 2, 10, 5], "iscrowd": 0},
        {"image_id": 1, "category_id": 3, "bbox": [0, 0, 4, 4], "iscrowd": 1},
        {"image_id": 2, "category_id": 25, "bbox": [0, 0, 1, 1], "iscrowd": 0},
    ]
    file = tmp_path / "instances.json"
    file.write_text(
        json.dumps({"images": immagini, "annotations": annotazioni, "categories": categorie}),
        encoding="utf-8",
    )
    return file


def _adattatore_coco(tmp_path, cmap, file=None, **kwargs):
    return CocoAdapter(
        file or _coco(tmp_path), tmp_path / "img", version="finta", license="CC BY 4.0",
        class_map=cmap, **kwargs,
    )


def test_coco_campioni_in_ordine_e_riquadri_convertiti(tmp_path, cmap_coco):
    campioni = list(_adattatore_coco(tmp_path, cmap_coco).samples())
    assert [c.image_id for c in campioni] == ["1", "2", "3"]
    (persona,) = campioni[0].ground_truth  # l'auto iscrowd è scartata
    assert persona.box == (1, 2, 11, 7)
    assert persona.label == "person"
    assert persona.score == GROUND_TRUTH_SCORE
    assert campioni[1].ground_truth == []  # giraffa esclusa dalla tabella
    assert campioni[2].ground_truth == []  # immagine senza annotazioni
    assert campioni[0].image.shape == (20, 40, 3)


def test_coco_include_crowd(tmp_path, cmap_coco):
    primo = next(_adattatore_coco(tmp_path, cmap_coco, include_crowd=True).samples())
    assert sorted(d.label for d in primo.ground_truth) == ["car", "person"]


def test_coco_max_images_e_metadati(tmp_path, cmap_coco):
    adattatore = _adattatore_coco(tmp_path, cmap_coco, max_images=2)
    assert len(adattatore) == 2
    assert [c.image_id for c in adattatore.samples()] == ["1", "2"]
    assert (adattatore.name, adattatore.version, adattatore.license) == ("coco", "finta", "CC BY 4.0")


def test_coco_categoria_non_mappata(tmp_path):
    cmap = ClassMap({"coco": {"person": "person", "giraffe": None}})
    with pytest.raises(UnmappedClassError, match="car"):
        list(_adattatore_coco(tmp_path, cmap, include_crowd=True).samples())


@pytest.mark.parametrize(
    "annotazione, messaggio",
    [
        ({"image_id": 9, "category_id": 1, "bbox": [0, 0, 1, 1]}, "image_id"),
        ({"image_id": 1, "category_id": 99, "bbox": [0, 0, 1, 1]}, "category_id"),
        ({"image_id": 1, "category_id": 1}, "bbox"),
        ({"image_id": 1, "category_id": 1, "bbox": [0, 0, 1]}, "quattro"),
        ({"image_id": 1, "category_id": 1, "bbox": [0, 0, -1, 1]}, "negativa"),
    ],
)
def test_coco_annotazioni_non_valide(tmp_path, cmap_coco, annotazione, messaggio):
    file = _coco(tmp_path, annotazioni=[annotazione])
    with pytest.raises(SchemaValidationError, match=messaggio) as info:
        _adattatore_coco(tmp_path, cmap_coco, file=file)
    assert info.value.path == str(file)


def test_coco_id_immagine_ripetuto(tmp_path, cmap_coco):
    file = _coco(tmp_path, immagini=[{"id": 1, "file_name": "a.png"}, {"id": 1, "file_name": "b.png"}], annotazioni=[])
    with pytest.raises(SchemaValidationError, match="ripetuto"):
        _adattatore_coco(tmp_path, cmap_coco, file=file)


def test_coco_elenco_mancante(tmp_path, cmap_coco):
    file = tmp_path / "x.json"
    file.write_text(json.dumps({"images": [], "annotations": []}), encoding="utf-8")
    (tmp_path / "img").mkdir()
    with pytest.raises(SchemaValidationError, match="categories"):
        _adattatore_coco(tmp_path, cmap_coco, file=file)


def test_coco_immagine_mancante(tmp_path, cmap_coco):
    file = _coco(tmp_path)
    (tmp_path / "img" / "a.png").unlink()
    with pytest.raises(FileNotFoundError, match="a.png"):
        list(_adattatore_coco(tmp_path, cmap_coco, file=file).samples())


def test_coco_file_o_cartella_mancanti(tmp_path, cmap_coco):
    with pytest.raises(FileNotFoundError):
        CocoAdapter(tmp_path / "manca.json", tmp_path, version="v", license="l", class_map=cmap_coco)
    file = _coco(tmp_path)
    with pytest.raises(FileNotFoundError):
        CocoAdapter(file, tmp_path / "manca", version="v", license="l", class_map=cmap_coco)


@pytest.mark.parametrize("kwargs", [{"version": ""}, {"license": " "}, {"max_images": 0}])
def test_coco_parametri_non_validi(tmp_path, cmap_coco, kwargs):
    argomenti = {"version": "v", "license": "l", **kwargs}
    with pytest.raises(ValueError):
        CocoAdapter(_coco(tmp_path), tmp_path / "img", class_map=cmap_coco, **argomenti)


def test_coco_sorgente_assente(tmp_path, cmap_coco):
    with pytest.raises(UnmappedClassError):
        _adattatore_coco(tmp_path, cmap_coco, class_source="acdc")


# --- YoloFormatAdapter -------------------------------------------------------------------


@pytest.fixture
def cmap_yolo() -> ClassMap:
    return ClassMap({"finto": {"gatto": "cat", "cane": "dog", "lampada": None}})


def _yolo(tmp_path, etichette: dict[str, str]) -> Path:
    for nome, testo in etichette.items():
        _immagine(tmp_path / "images" / "val" / f"{nome}.jpg", 100, 50)
        file = tmp_path / "labels" / "val" / f"{nome}.txt"
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes(testo.encode("utf-8"))
    return tmp_path


def _adattatore_yolo(radice, cmap, **kwargs):
    return YoloFormatAdapter(
        radice, "val", class_names=("gatto", "cane", "lampada"), name="finto", version="v",
        license="l", class_map=cmap, **kwargs,
    )


def test_yolo_conversione_righe_vuote_e_crlf(tmp_path, cmap_yolo):
    radice = _yolo(tmp_path, {"b": "1 0.5 0.5 0.2 0.4\r\n\r\n2 0.1 0.1 0.1 0.1\r\n", "a": ""})
    campioni = list(_adattatore_yolo(radice, cmap_yolo).samples())
    assert [c.image_id for c in campioni] == ["a", "b"]
    assert campioni[0].ground_truth == []
    (cane,) = campioni[1].ground_truth  # la lampada è esclusa
    assert cane.label == "dog"
    assert cane.box == pytest.approx((40.0, 15.0, 60.0, 35.0))


@pytest.mark.parametrize(
    "riga, messaggio",
    [("1 0.5 0.5 0.2", "5 valori"), ("x 0.5 0.5 0.2 0.2", "non numerico"), ("7 0.5 0.5 0.2 0.2", "fuori")],
)
def test_yolo_righe_non_valide(tmp_path, cmap_yolo, riga, messaggio):
    radice = _yolo(tmp_path, {"a": "0 0.5 0.5 0.1 0.1\n" + riga + "\n"})
    with pytest.raises(SchemaValidationError, match=messaggio) as info:
        list(_adattatore_yolo(radice, cmap_yolo).samples())
    assert info.value.line == 2


def test_yolo_etichette_mancanti(tmp_path, cmap_yolo):
    radice = _yolo(tmp_path, {"a": ""})
    (radice / "labels" / "val" / "a.txt").unlink()
    with pytest.raises(FileNotFoundError, match="a.txt"):
        list(_adattatore_yolo(radice, cmap_yolo).samples())


def test_yolo_cartelle_mancanti(tmp_path, cmap_yolo):
    with pytest.raises(FileNotFoundError):
        _adattatore_yolo(tmp_path, cmap_yolo)


def test_yolo_max_images(tmp_path, cmap_yolo):
    radice = _yolo(tmp_path, {"a": "", "b": "", "c": ""})
    adattatore = _adattatore_yolo(radice, cmap_yolo, max_images=2)
    assert len(adattatore) == 2
    assert [c.image_id for c in adattatore.samples()] == ["a", "b"]


# --- HomeObjects-3K ----------------------------------------------------------------------


def test_tabella_homeobjects_copre_tutte_le_classi():
    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    assert set(cmap.labels("homeobjects")) == set(HOMEOBJECTS_CLASSES)
    coco = set(cmap.labels("coco"))
    for classe in HOMEOBJECTS_CLASSES:
        comune = cmap.to_common("homeobjects", classe)
        assert comune is None or comune in coco


HOMEOBJECTS = RADICE / "data" / "homeobjects-3K"


@pytest.mark.skipif(not HOMEOBJECTS.is_dir(), reason=f"dataset non scaricato in {HOMEOBJECTS}")
def test_homeobjects_vero():
    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    adattatore = HomeObjectsAdapter(HOMEOBJECTS, "val", class_map=cmap, max_images=3)
    assert len(HomeObjectsAdapter(HOMEOBJECTS, "val", class_map=cmap)) == 403
    campioni = list(adattatore.samples())
    assert len(campioni) == 3
    assert all(c.image.dtype == np.uint8 and c.image.shape[2] == 3 for c in campioni)
    assert adattatore.license == "AGPL-3.0"


# --- Cityscapes e Foggy Cityscapes ------------------------------------------------------

from boss_bench.data.adapters import (  # noqa: E402
    FOGGY_BETAS,
    CityscapesFormatAdapter,
    FoggyCityscapesAdapter,
    boxes_from_instance_ids,
)


def test_boxes_from_instance_ids():
    mappa = np.zeros((6, 8), dtype=np.uint16)
    mappa[1:3, 2:5] = 26001  # auto, istanza 1
    mappa[4, 7] = 24000 + 3  # persona di un solo pixel
    mappa[0, 0] = 26  # gruppo di auto senza istanze: nessun riquadro
    assert boxes_from_instance_ids(mappa) == [
        ((7.0, 4.0, 8.0, 5.0), "person"),
        ((2.0, 1.0, 5.0, 3.0), "car"),
    ]


def test_boxes_from_instance_ids_errori():
    with pytest.raises(ValueError, match="sconosciuta"):
        boxes_from_instance_ids(np.full((2, 2), 7001, dtype=np.uint16))
    with pytest.raises(ValueError):
        boxes_from_instance_ids(np.zeros((2, 2, 3), dtype=np.uint16))


@pytest.fixture
def cmap_cityscapes() -> ClassMap:
    return ClassMap({"cityscapes": {"person": "person", "rider": "person", "car": "car", "trailer": None}})


def _cityscapes(tmp_path, suffisso="leftImg8bit_foggy_beta_0.02", nomi=("b_000000_000002", "a_000000_000001")):
    for nome in nomi:
        citta = nome.split("_")[0]
        _immagine(tmp_path / "img" / "val" / citta / f"{nome}_{suffisso}.png", 8, 6)
        mappa = np.zeros((6, 8), dtype=np.uint16)
        mappa[0:2, 0:3] = 25001  # ciclista
        mappa[3:5, 4:8] = 30001  # rimorchio, escluso
        gt = tmp_path / "gt" / "val" / citta / f"{nome}_gtFine_instanceIds.png"
        gt.parent.mkdir(parents=True, exist_ok=True)
        Image.fromarray(mappa).save(gt)
    return tmp_path


def test_foggy_cityscapes(tmp_path, cmap_cityscapes):
    radice = _cityscapes(tmp_path)
    adattatore = FoggyCityscapesAdapter(radice / "img", radice / "gt", class_map=cmap_cityscapes)
    campioni = list(adattatore.samples())
    assert [c.image_id for c in campioni] == ["a_000000_000001", "b_000000_000002"]
    (ciclista,) = campioni[0].ground_truth
    assert (ciclista.box, ciclista.label) == ((0.0, 0.0, 3.0, 2.0), "person")
    assert adattatore.name == "foggy_cityscapes"
    assert "0.02" in adattatore.version


def test_foggy_cityscapes_beta_non_valido(tmp_path, cmap_cityscapes):
    radice = _cityscapes(tmp_path)
    with pytest.raises(ValueError, match="beta"):
        FoggyCityscapesAdapter(radice / "img", radice / "gt", beta="0.03", class_map=cmap_cityscapes)
    assert FOGGY_BETAS == ("0.005", "0.01", "0.02")


def test_cityscapes_nessuna_immagine_col_suffisso(tmp_path, cmap_cityscapes):
    radice = _cityscapes(tmp_path)
    with pytest.raises(FileNotFoundError, match="nessuna immagine"):
        FoggyCityscapesAdapter(radice / "img", radice / "gt", beta="0.01", class_map=cmap_cityscapes)


def test_cityscapes_annotazione_mancante(tmp_path, cmap_cityscapes):
    radice = _cityscapes(tmp_path)
    (radice / "gt" / "val" / "a" / "a_000000_000001_gtFine_instanceIds.png").unlink()
    with pytest.raises(FileNotFoundError, match="annotazione"):
        list(FoggyCityscapesAdapter(radice / "img", radice / "gt", class_map=cmap_cityscapes).samples())


def test_cityscapes_dimensioni_diverse(tmp_path, cmap_cityscapes):
    radice = _cityscapes(tmp_path, nomi=("a_000000_000001",))
    Image.fromarray(np.zeros((3, 3), dtype=np.uint16)).save(
        radice / "gt" / "val" / "a" / "a_000000_000001_gtFine_instanceIds.png"
    )
    with pytest.raises(ValueError, match="dimensioni"):
        list(FoggyCityscapesAdapter(radice / "img", radice / "gt", class_map=cmap_cityscapes).samples())


def test_cityscapes_formato_generico_e_max_images(tmp_path, cmap_cityscapes):
    radice = _cityscapes(tmp_path, suffisso="leftImg8bit")
    adattatore = CityscapesFormatAdapter(
        radice / "img", radice / "gt", "val", image_suffix="leftImg8bit", name="cityscapes",
        version="v", license="l", class_map=cmap_cityscapes, max_images=1,
    )
    assert len(adattatore) == 1
    assert next(adattatore.samples()).image_id == "a_000000_000001"


def test_tabella_cityscapes_copre_le_istanze():
    from boss_bench.data.adapters.cityscapes import INSTANCE_CLASSES

    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    assert set(cmap.labels("cityscapes")) == set(INSTANCE_CLASSES.values())
