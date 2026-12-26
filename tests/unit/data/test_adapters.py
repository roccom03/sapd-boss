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


def test_coco_regioni_folla_a_parte(tmp_path, cmap_coco):
    """Le annotazioni iscrowd escono da crowd_regions con etichetta comune, con o senza include_crowd."""
    for include in (False, True):
        regioni = _adattatore_coco(tmp_path, cmap_coco, include_crowd=include).crowd_regions()
        assert list(regioni) == ["1"]
        (auto,) = regioni["1"]
        assert (auto.box, auto.label) == ((0, 0, 4, 4), "car")
    annotazioni = [{"image_id": 1, "category_id": 25, "bbox": [0, 0, 4, 4], "iscrowd": 1}]
    assert _adattatore_coco(tmp_path, cmap_coco, file=_coco(tmp_path, annotazioni)).crowd_regions() == {}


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


COCO = RADICE / "data" / "coco"


@pytest.mark.skipif(not (COCO / "val2017").is_dir(), reason=f"COCO val2017 non estratto in {COCO}")
def test_coco_val2017_vero():
    """Dati veri: 5000 immagini; 36781 annotazioni, di cui 446 ``iscrowd`` scartate."""
    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    argomenti = dict(version="val2017", license="CC BY 4.0", class_map=cmap)
    annotazioni = COCO / "annotations" / "instances_val2017.json"
    adattatore = CocoAdapter(annotazioni, COCO / "val2017", **argomenti)
    assert len(adattatore) == 5000
    assert sum(len(v) for v in adattatore._boxes.values()) == 36781 - 446
    con_folle = CocoAdapter(annotazioni, COCO / "val2017", include_crowd=True, **argomenti)
    assert sum(len(v) for v in con_folle._boxes.values()) == 36781
    campione = next(CocoAdapter(annotazioni, COCO / "val2017", max_images=1, **argomenti).samples())
    assert campione.image_id == "139"
    assert campione.image.shape == (426, 640, 3)
    assert len(campione.ground_truth) == 20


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
    CityscapesAdapter,
    CityscapesFormatAdapter,
    FoggyCityscapesAdapter,
    boxes_from_instance_ids,
    group_boxes_from_instance_ids,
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


def test_group_boxes_from_instance_ids():
    mappa = np.zeros((6, 8), dtype=np.uint16)
    mappa[0:2, 0:2] = 26  # primo gruppo di auto
    mappa[2, 2] = 26  # tocca il primo in diagonale: stessa regione
    mappa[4:6, 6:8] = 26  # secondo gruppo, staccato
    mappa[5, 0] = 24  # gruppo di persone
    mappa[1:3, 4:6] = 26001  # istanza: non è un gruppo
    mappa[3, 3] = 7  # classe senza istanze (strada): ignorata
    assert group_boxes_from_instance_ids(mappa) == [
        ((0.0, 5.0, 1.0, 6.0), "person"),
        ((0.0, 0.0, 3.0, 3.0), "car"),
        ((6.0, 4.0, 8.0, 6.0), "car"),
    ]
    assert group_boxes_from_instance_ids(np.zeros((2, 2), dtype=np.uint16)) == []
    with pytest.raises(ValueError):
        group_boxes_from_instance_ids(np.zeros((2, 2, 3), dtype=np.uint16))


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


def test_cityscapes_regioni_di_gruppo(tmp_path, cmap_cityscapes):
    radice = _cityscapes(tmp_path)
    gt = radice / "gt" / "val" / "a" / "a_000000_000001_gtFine_instanceIds.png"
    mappa = np.array(Image.open(gt))
    mappa[5, 0:2] = 25  # gruppo di ciclisti -> person
    mappa[0, 7] = 30  # gruppo di rimorchi, classe esclusa
    Image.fromarray(mappa).save(gt)
    adattatore = FoggyCityscapesAdapter(radice / "img", radice / "gt", class_map=cmap_cityscapes)
    regioni = adattatore.crowd_regions()
    assert list(regioni) == ["a_000000_000001"]
    (gruppo,) = regioni["a_000000_000001"]
    assert (gruppo.box, gruppo.label) == ((0.0, 5.0, 2.0, 6.0), "person")
    gt.unlink()
    with pytest.raises(FileNotFoundError, match="annotazione"):
        adattatore.crowd_regions()


def test_cityscapes_senza_nebbia(tmp_path, cmap_cityscapes):
    """Le immagini pulite hanno il suffisso leftImg8bit e le stesse annotazioni."""
    radice = _cityscapes(tmp_path, suffisso="leftImg8bit")
    adattatore = CityscapesAdapter(radice / "img", radice / "gt", class_map=cmap_cityscapes)
    campioni = list(adattatore.samples())
    assert [c.image_id for c in campioni] == ["a_000000_000001", "b_000000_000002"]
    assert (adattatore.name, adattatore.version) == ("cityscapes", "leftImg8bit_trainvaltest.zip")


def test_cityscapes_non_legge_le_immagini_con_nebbia(tmp_path, cmap_cityscapes):
    radice = _cityscapes(tmp_path)
    with pytest.raises(FileNotFoundError, match="leftImg8bit.png"):
        CityscapesAdapter(radice / "img", radice / "gt", class_map=cmap_cityscapes)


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


CITYSCAPES = RADICE / "data" / "cityscapes"


@pytest.mark.skipif(
    not (CITYSCAPES / "leftImg8bit_foggy" / "val").is_dir(), reason=f"Foggy Cityscapes non estratto in {CITYSCAPES}"
)
def test_foggy_cityscapes_vero():
    """Dati veri: 500 immagini di validazione per ogni beta, tutte con l'annotazione."""
    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    for beta in FOGGY_BETAS:
        adattatore = FoggyCityscapesAdapter(
            CITYSCAPES / "leftImg8bit_foggy", CITYSCAPES / "gtFine", beta=beta, class_map=cmap
        )
        assert len(adattatore) == 500
    campione = next(adattatore.samples())
    assert campione.image.shape == (1024, 2048, 3)
    assert campione.ground_truth


@pytest.mark.skipif(
    not (CITYSCAPES / "leftImg8bit" / "val").is_dir(), reason=f"Cityscapes pulito non estratto in {CITYSCAPES}"
)
def test_cityscapes_pulito_vero():
    """Dati veri: le stesse 500 immagini di validazione di Foggy Cityscapes, senza nebbia."""
    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    pulito = CityscapesAdapter(CITYSCAPES / "leftImg8bit", CITYSCAPES / "gtFine", class_map=cmap)
    assert len(pulito) == 500
    nebbia = FoggyCityscapesAdapter(CITYSCAPES / "leftImg8bit_foggy", CITYSCAPES / "gtFine", class_map=cmap)
    assert [p.name.split("_leftImg8bit")[0] for p in pulito._images] == [
        p.name.split("_leftImg8bit")[0] for p in nebbia._images
    ]


def test_tabella_cityscapes_copre_le_istanze():
    from boss_bench.data.adapters.cityscapes import INSTANCE_CLASSES

    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    assert set(cmap.labels("cityscapes")) == set(INSTANCE_CLASSES.values())


# --- BDD100K -----------------------------------------------------------------------------

from boss_bench.data.adapters import TIMES_OF_DAY, WEATHERS, Bdd100kAdapter, boxes_from_bdd_label  # noqa: E402


@pytest.fixture
def cmap_bdd() -> ClassMap:
    return ClassMap({"bdd100k": {"car": "car", "rider": "person", "traffic sign": None}})


def _bdd_etichetta(nome, weather="clear", timeofday="daytime", oggetti=None):
    oggetti = oggetti if oggetti is not None else [
        {"category": "car", "id": 0, "box2d": {"x1": 1.5, "y1": 2, "x2": 10, "y2": 8}},
        {"category": "rider", "id": 1, "box2d": {"x1": 0, "y1": 0, "x2": 4, "y2": 4}},
        {"category": "traffic sign", "id": 2, "box2d": {"x1": 5, "y1": 5, "x2": 6, "y2": 6}},
        {"category": "lane/crosswalk", "id": 3, "poly2d": [{"vertices": [[0, 0], [1, 1]]}]},
        {"category": "car", "id": 4, "box2d": {"x1": 3, "y1": 3, "x2": 3, "y2": 9}},  # area nulla
    ]
    return {
        "name": nome,
        "attributes": {"weather": weather, "scene": "city street", "timeofday": timeofday},
        "frames": [{"timestamp": 10000, "objects": oggetti}],
    }


def _bdd(tmp_path, etichette, immagini=True):
    for etichetta in etichette:
        file = tmp_path / "labels" / "val" / f"{etichetta['name']}.json"
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(json.dumps(etichetta), encoding="utf-8")
        if immagini:
            _immagine(tmp_path / "images" / "val" / f"{etichetta['name']}.jpg", 16, 12)
    return tmp_path


def test_boxes_from_bdd_label():
    riquadri, nulli = boxes_from_bdd_label(_bdd_etichetta("a"))
    assert riquadri == [
        ((1.5, 2.0, 10.0, 8.0), "car"),
        ((0.0, 0.0, 4.0, 4.0), "rider"),
        ((5.0, 5.0, 6.0, 6.0), "traffic sign"),
    ]
    assert nulli == 1


@pytest.mark.parametrize(
    "etichetta, messaggio",
    [
        ({"name": "a", "attributes": {}, "frames": []}, "un solo fotogramma"),
        (_bdd_etichetta("a", oggetti=[{"category": "car", "box2d": {"x1": 5, "y1": 0, "x2": 1, "y2": 1}}]),
         "non ordinate"),
    ],
)
def test_boxes_from_bdd_label_errori(etichetta, messaggio):
    with pytest.raises(SchemaValidationError, match=messaggio):
        boxes_from_bdd_label(etichetta)


def test_bdd100k_conversione_e_ordine(tmp_path, cmap_bdd):
    radice = _bdd(tmp_path, [_bdd_etichetta("b"), _bdd_etichetta("a")])
    adattatore = Bdd100kAdapter(radice / "images", radice / "labels", class_map=cmap_bdd)
    campioni = list(adattatore.samples())
    assert [c.image_id for c in campioni] == ["a", "b"]
    assert [(d.box, d.label) for d in campioni[0].ground_truth] == [
        ((1.5, 2.0, 10.0, 8.0), "car"),
        ((0.0, 0.0, 4.0, 4.0), "person"),
    ]
    assert campioni[0].ground_truth[0].score == GROUND_TRUTH_SCORE
    assert campioni[0].image.shape == (12, 16, 3)
    assert adattatore.degenerate_boxes == 2
    assert adattatore.name == "bdd100k"


def test_bdd100k_filtri(tmp_path, cmap_bdd):
    radice = _bdd(tmp_path, [
        _bdd_etichetta("pioggia_notte", "rainy", "night"),
        _bdd_etichetta("pioggia_giorno", "rainy", "daytime"),
        _bdd_etichetta("sereno_notte", "clear", "night"),
    ])
    pioggia = Bdd100kAdapter(radice / "images", radice / "labels", class_map=cmap_bdd, weather={"rainy"})
    assert [c.image_id for c in pioggia.samples()] == ["pioggia_giorno", "pioggia_notte"]
    assert "weather=rainy" in pioggia.version
    entrambi = Bdd100kAdapter(
        radice / "images", radice / "labels", class_map=cmap_bdd, weather={"rainy"}, time_of_day={"night"},
    )
    assert len(entrambi) == 1
    limitato = Bdd100kAdapter(radice / "images", radice / "labels", class_map=cmap_bdd, max_images=2)
    assert len(limitato) == 2


@pytest.mark.parametrize(
    "argomenti, messaggio",
    [
        ({"weather": {"sunny"}}, "sconosciuti"),
        ({"time_of_day": "night"}, "insieme"),
        ({"weather": set()}, "vuoto"),
        ({"max_images": 0}, "max_images"),
    ],
)
def test_bdd100k_argomenti_non_validi(tmp_path, cmap_bdd, argomenti, messaggio):
    radice = _bdd(tmp_path, [_bdd_etichetta("a")])
    with pytest.raises(ValueError, match=messaggio):
        Bdd100kAdapter(radice / "images", radice / "labels", class_map=cmap_bdd, **argomenti)


def test_bdd100k_nessuna_immagine_nel_filtro(tmp_path, cmap_bdd):
    radice = _bdd(tmp_path, [_bdd_etichetta("a")])
    with pytest.raises(FileNotFoundError, match="filtro"):
        Bdd100kAdapter(radice / "images", radice / "labels", class_map=cmap_bdd, weather={"foggy"})


def test_bdd100k_classe_non_mappata_subito(tmp_path, cmap_bdd):
    oggetti = [{"category": "bus", "box2d": {"x1": 0, "y1": 0, "x2": 1, "y2": 1}}]
    radice = _bdd(tmp_path, [_bdd_etichetta("a", oggetti=oggetti)])
    with pytest.raises(UnmappedClassError):
        Bdd100kAdapter(radice / "images", radice / "labels", class_map=cmap_bdd)


def test_bdd100k_nome_e_json_non_validi(tmp_path, cmap_bdd):
    radice = _bdd(tmp_path, [_bdd_etichetta("a")])
    (radice / "labels" / "val" / "a.json").write_text(json.dumps(_bdd_etichetta("altro")), encoding="utf-8")
    with pytest.raises(SchemaValidationError, match="name"):
        Bdd100kAdapter(radice / "images", radice / "labels", class_map=cmap_bdd)
    (radice / "labels" / "val" / "a.json").write_text("{", encoding="utf-8")
    with pytest.raises(SchemaValidationError, match="JSON"):
        Bdd100kAdapter(radice / "images", radice / "labels", class_map=cmap_bdd)


def test_bdd100k_immagine_mancante(tmp_path, cmap_bdd):
    radice = _bdd(tmp_path, [_bdd_etichetta("a")], immagini=False)
    (radice / "images" / "val").mkdir(parents=True)
    adattatore = Bdd100kAdapter(radice / "images", radice / "labels", class_map=cmap_bdd)
    with pytest.raises(FileNotFoundError):
        list(adattatore.samples())


def test_bdd100k_cartelle_mancanti(tmp_path, cmap_bdd):
    with pytest.raises(FileNotFoundError, match="cartella"):
        Bdd100kAdapter(tmp_path / "images", tmp_path / "labels", class_map=cmap_bdd)


def test_valori_attributi_bdd100k():
    assert "rainy" in WEATHERS and "foggy" in WEATHERS
    assert "night" in TIMES_OF_DAY


BDD100K = RADICE / "data" / "bdd100k"


@pytest.mark.skipif(not (BDD100K / "labels" / "100k" / "val").is_dir(), reason=f"etichette non estratte in {BDD100K}")
def test_bdd100k_etichette_vere(tmp_path):
    """Etichette vere di validazione: la tabella copre tutte le categorie con riquadro."""
    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    immagini = BDD100K / "images" / "100k"
    if not (immagini / "val").is_dir():
        immagini = tmp_path  # solo etichette: le immagini si leggono in samples()
        (immagini / "val").mkdir()
    tutte = Bdd100kAdapter(immagini, BDD100K / "labels" / "100k", class_map=cmap)
    assert len(tutte) == 10000
    assert tutte.degenerate_boxes == 52
    assert len(Bdd100kAdapter(immagini, BDD100K / "labels" / "100k", class_map=cmap, weather={"rainy"})) == 738
    if immagini != tmp_path:
        assert next(tutte.samples()).image.shape == (720, 1280, 3)


def test_tabella_bdd100k_copre_le_categorie_con_riquadro():
    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    assert set(cmap.labels("bdd100k")) == {
        "person", "rider", "car", "truck", "bus", "train", "motor", "bike", "traffic light", "traffic sign",
    }


# --- ExDark ------------------------------------------------------------------------------

from boss_bench.data.adapters import (  # noqa: E402
    EXDARK_CLASSES,
    EXDARK_LIGHTING,
    ExDarkAdapter,
    boxes_from_bbgt,
    read_image_list,
)

EXDARK = RADICE / "data" / "exdark"
_BBGT = "% bbGt version=3\n"


def _riga_bbgt(classe, l, t, w, h, ign=0):
    return f"{classe} {l} {t} {w} {h} 0 0 0 0 0 {ign} 0\n"


@pytest.fixture
def cmap_exdark() -> ClassMap:
    return ClassMap({"exdark": {"People": "person", "Car": "car", "Table": None}})


def _exdark(tmp_path, file: dict, lista: str | None = None) -> Path:
    """``file``: ``{"Classe/nome immagine": (testo bbGt o None, (larghezza, altezza))}``."""
    for relativo, (testo, dimensioni) in file.items():
        _immagine(tmp_path / "ExDark" / relativo, *dimensioni)
        if testo is not None:
            annotazione = tmp_path / "ExDark_Annno" / f"{relativo}.txt"
            annotazione.parent.mkdir(parents=True, exist_ok=True)
            annotazione.write_text(testo, encoding="utf-8")
    (tmp_path / "ExDark_Annno").mkdir(exist_ok=True)
    if lista is not None:
        (tmp_path / "imageclasslist.txt").write_text(
            "Name | Class | Light | In/Out | Train/Val/Test\r\n" + lista, encoding="utf-8"
        )
    return tmp_path


def test_boxes_from_bbgt():
    testo = _BBGT + _riga_bbgt("People", 1, 2, 3, 4) + "\r\n" + _riga_bbgt("Car", 0, 0, 10, 5)
    assert boxes_from_bbgt(testo.replace("\n", "\r\n")) == [
        ((1.0, 2.0, 4.0, 6.0), "People"), ((0.0, 0.0, 10.0, 5.0), "Car"),
    ]
    assert boxes_from_bbgt(_BBGT) == []


@pytest.mark.parametrize(
    "testo, messaggio",
    [
        ("", "intestazione"),
        (_riga_bbgt("Car", 0, 0, 1, 1), "intestazione"),
        (_BBGT + "Car 0 0 1 1\n", "12 campi"),
        (_BBGT + "Car 0 0 x 1 0 0 0 0 0 0 0\n", "numero non valido"),
        (_BBGT + _riga_bbgt("Car", 0, 0, 0, 1), "non positiva"),
        (_BBGT + _riga_bbgt("Car", 0, 0, 1, 1, ign=1), "ign"),
    ],
)
def test_boxes_from_bbgt_errori(testo, messaggio):
    with pytest.raises(SchemaValidationError, match=messaggio):
        boxes_from_bbgt(testo, "a.txt")


def test_exdark_conversione_ordine_maiuscole_taglio_e_vuoti(tmp_path, cmap_exdark):
    radice = _exdark(tmp_path, {
        "People/b_2.jpg": (_BBGT + _riga_bbgt("People", 1, 2, 3, 4) + _riga_bbgt("Table", 0, 0, 5, 5), (40, 20)),
        "Car/a_1.JPG": (None, (40, 20)),
        "People/c_3.png": (_BBGT, (40, 20)),
        "Car/d_4.jpg": (_BBGT + _riga_bbgt("Car", -2, 15, 50, 10), (40, 20)),
    })
    (radice / "ExDark_Annno" / "Car").mkdir(exist_ok=True)
    (radice / "ExDark_Annno" / "Car" / "a_1.jpg.txt").write_text(_BBGT + _riga_bbgt("Car", 0, 0, 4, 4))
    adattatore = ExDarkAdapter(radice, class_map=cmap_exdark)
    assert len(adattatore) == 3
    assert adattatore.empty_annotations == ["c_3"]
    assert adattatore.clipped_boxes == 1
    campioni = list(adattatore.samples())
    assert [c.image_id for c in campioni] == ["a_1", "b_2", "d_4"]
    assert [d.box for d in campioni[1].ground_truth] == [(1.0, 2.0, 4.0, 6.0)]  # Table esclusa
    assert campioni[2].ground_truth[0].box == (0.0, 15.0, 40.0, 20.0)
    assert campioni[2].ground_truth[0].label == "car"
    assert all(d.score == GROUND_TRUTH_SCORE for c in campioni for d in c.ground_truth)
    assert (adattatore.name, adattatore.class_source) == ("exdark", "exdark")
    assert adattatore.version == "ExDark.zip (2022), tutte le immagini"


def _exdark_con_lista(tmp_path):
    righe = _riga_bbgt("People", 0, 0, 4, 4)
    return _exdark(
        tmp_path,
        {f"People/{n}.jpg": (_BBGT + righe, (40, 20)) for n in ("a", "b", "c")},
        lista="a.jpg 11 1 1 1\r\nB.JPG 11 2 2 3\r\nc.jpg 11 1 2 3\r\n",
    )


def test_exdark_filtri(tmp_path, cmap_exdark):
    radice = _exdark_con_lista(tmp_path)
    prova = lambda **k: [i for i, _, _ in ExDarkAdapter(radice, class_map=cmap_exdark, **k)._items]
    assert prova(split="test") == ["b", "c"]
    assert prova(lighting={"low"}) == ["a", "c"]
    assert prova(split="test", lighting={"low"}) == ["c"]
    assert prova(max_images=2) == ["a", "b"]
    assert ExDarkAdapter(radice, class_map=cmap_exdark, split="test", lighting={"low"}).version == (
        "ExDark.zip (2022), test, lighting=low"
    )
    with pytest.raises(FileNotFoundError, match="supera il filtro"):
        ExDarkAdapter(radice, class_map=cmap_exdark, split="val")


@pytest.mark.parametrize(
    "argomenti, messaggio",
    [
        ({"split": "prova"}, "split sconosciuto"),
        ({"lighting": "low"}, "insieme"),
        ({"lighting": set()}, "vuoto"),
        ({"lighting": {"buio"}}, "sconosciuti"),
        ({"max_images": 0}, "positivo"),
    ],
)
def test_exdark_argomenti_non_validi(tmp_path, cmap_exdark, argomenti, messaggio):
    with pytest.raises(ValueError, match=messaggio):
        ExDarkAdapter(_exdark_con_lista(tmp_path), class_map=cmap_exdark, **argomenti)


def test_exdark_lista_mancante_o_incompleta(tmp_path, cmap_exdark):
    radice = _exdark_con_lista(tmp_path)
    with pytest.raises(FileNotFoundError, match="lista"):
        ExDarkAdapter(radice, class_map=cmap_exdark, split="test", image_list=tmp_path / "manca.txt")
    (radice / "imageclasslist.txt").write_text("Name\na.jpg 11 1 1 1\n")
    with pytest.raises(SchemaValidationError, match="non è nella lista"):
        ExDarkAdapter(radice, class_map=cmap_exdark, split="train")


@pytest.mark.parametrize(
    "righe, messaggio",
    [
        ("a.jpg 11 1 1\n", "riga non valida"),
        ("a.jpg 13 1 1 1\n", "riga non valida"),
        ("a.jpg 11 0 1 1\n", "riga non valida"),
        ("a.jpg 11 1 1 4\n", "riga non valida"),
        ("a.jpg 11 1 1 1\nA.JPG 11 1 1 1\n", "ripetuta"),
    ],
)
def test_read_image_list_errori(tmp_path, righe, messaggio):
    (tmp_path / "l.txt").write_text("Name\n" + righe)
    with pytest.raises(SchemaValidationError, match=messaggio):
        read_image_list(tmp_path / "l.txt")


def test_read_image_list(tmp_path):
    (tmp_path / "l.txt").write_text("Name\nA.JPG 12 10 2 2\n\n")
    assert read_image_list(tmp_path / "l.txt") == {
        "a.jpg": {"class": "Table", "lighting": "twilight", "place": "outdoor", "split": "val"}
    }


def test_exdark_file_mancanti(tmp_path, cmap_exdark):
    with pytest.raises(FileNotFoundError, match="cartella"):
        ExDarkAdapter(tmp_path, class_map=cmap_exdark)
    radice = _exdark(tmp_path, {"Car/a.jpg": (_BBGT + _riga_bbgt("Car", 0, 0, 2, 2), (40, 20))})
    (radice / "ExDark_Annno" / "Car" / "z.jpg.txt").write_text(_BBGT)
    with pytest.raises(FileNotFoundError, match="immagine dell'annotazione"):
        ExDarkAdapter(radice, class_map=cmap_exdark)
    (radice / "ExDark_Annno" / "Car" / "z.jpg.txt").unlink()
    _immagine(radice / "ExDark" / "Car" / "y.jpg")
    with pytest.raises(FileNotFoundError, match="senza annotazione"):
        ExDarkAdapter(radice, class_map=cmap_exdark)
    assert len(ExDarkAdapter(radice, class_map=cmap_exdark, max_images=1)) == 1


def _distingue_maiuscole(cartella):
    """Vero se il file system di ``cartella`` distingue i nomi per maiuscole e minuscole."""
    (cartella / "prova_maiuscole").write_text("")
    return not (cartella / "PROVA_MAIUSCOLE").exists()


def test_exdark_nomi_ripetuti(tmp_path, cmap_exdark):
    righe = _BBGT + _riga_bbgt("Car", 0, 0, 2, 2)
    radice = _exdark(tmp_path, {"Car/a.jpg": (righe, (40, 20)), "People/a.png": (righe, (40, 20))})
    with pytest.raises(SchemaValidationError, match="ripetuto"):
        ExDarkAdapter(radice, class_map=cmap_exdark)


def test_exdark_nomi_diversi_solo_per_maiuscole(tmp_path, cmap_exdark):
    if not _distingue_maiuscole(tmp_path):
        pytest.skip("il file system non distingue le maiuscole (Windows, macOS): A.JPG sovrascrive a.jpg")
    righe = _BBGT + _riga_bbgt("Car", 0, 0, 2, 2)
    radice = _exdark(tmp_path, {"Car/a.jpg": (righe, (40, 20))})
    _immagine(radice / "ExDark" / "Car" / "A.JPG")
    with pytest.raises(SchemaValidationError, match="maiuscole"):
        ExDarkAdapter(radice, class_map=cmap_exdark)


def test_exdark_classe_non_mappata_e_riquadro_fuori(tmp_path, cmap_exdark):
    radice = _exdark(tmp_path, {"Car/a.jpg": (_BBGT + _riga_bbgt("Dog", 0, 0, 2, 2), (40, 20))})
    with pytest.raises(UnmappedClassError):
        ExDarkAdapter(radice, class_map=cmap_exdark)
    (radice / "ExDark_Annno" / "Car" / "a.jpg.txt").write_text(_BBGT + _riga_bbgt("Car", 45, 0, 2, 2))
    with pytest.raises(SchemaValidationError, match="fuori dall'immagine"):
        ExDarkAdapter(radice, class_map=cmap_exdark)


def test_tabella_exdark_copre_le_classi():
    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    assert set(cmap.labels("exdark")) == set(EXDARK_CLASSES)
    assert len(EXDARK_LIGHTING) == 10


@pytest.mark.skipif(not (EXDARK / "ExDark").is_dir(), reason=f"ExDark non estratto in {EXDARK}")
def test_exdark_vero():
    """Dati veri: 7363 immagini, una con annotazione vuota; 50 riquadri escono dal bordo."""
    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    tutte = ExDarkAdapter(EXDARK, class_map=cmap)
    assert len(tutte) == 7362
    assert tutte.empty_annotations == ["2015_05894"]
    assert tutte.clipped_boxes == 50
    if (EXDARK / "imageclasslist.txt").is_file():
        assert len(ExDarkAdapter(EXDARK, class_map=cmap, split="test")) == 2563
    campione = next(ExDarkAdapter(EXDARK, class_map=cmap, max_images=1).samples())
    assert campione.image_id == "2015_00001"
    assert campione.image.dtype == np.uint8 and campione.image.shape[2] == 3


# --- ACDC --------------------------------------------------------------------------------

from boss_bench.data.adapters import (  # noqa: E402
    ACDC_CONDITIONS,
    AcdcAdapter,
    acdc_base_name,
)

_CATEGORIE_ACDC = [{"id": 24, "name": "person"}, {"id": 25, "name": "rider"}, {"id": 26, "name": "car"}]


def _acdc_json(path: Path, immagini: list[dict], annotazioni: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        json.dumps({"images": immagini, "annotations": annotazioni, "categories": _CATEGORIE_ACDC}),
        encoding="utf-8",
    )


def _acdc(tmp_path) -> Path:
    """Nebbia con tre immagini avverse, di cui due col riferimento annotato; un riferimento di neve."""
    radice = tmp_path / "acdc"
    avverse = []
    for i, nome in enumerate(("S1_frame_000003", "S1_frame_000001", "S2_frame_000002")):
        file_name = f"fog/val/{nome[:2]}/{nome}_rgb_anon.png"
        _immagine(radice / "rgb_anon" / file_name)
        avverse.append({"id": i, "file_name": file_name})
    _acdc_json(
        radice / "gt_detection" / "fog" / "instancesonly_fog_val_gt_detection.json",
        avverse,
        [
            {"id": 1, "image_id": 0, "category_id": 24, "bbox": [1, 2, 3, 4], "iscrowd": 0},
            {"id": 2, "image_id": 1, "category_id": 26, "bbox": [0, 0, 5, 5], "iscrowd": 1},
        ],
    )
    riferimenti = []
    for i, file_name in enumerate((
        "fog/val_ref/S1/S1_frame_000003_rgb_ref_anon.png",
        "fog/val_ref/S2/S2_frame_000002_rgb_ref_anon.png",
        "snow/val_ref/S9/S9_frame_000009_rgb_ref_anon.png",
    )):
        _immagine(radice / "rgb_anon" / file_name)
        riferimenti.append({"id": 100 + i, "file_name": file_name})
    _acdc_json(
        radice / "gt_detection" / "instancesonly_val_gt_ref_detection.json",
        riferimenti,
        [{"id": 9, "image_id": 100, "category_id": 25, "bbox": [2, 2, 2, 2], "iscrowd": 0}],
    )
    return radice


def test_acdc_base_name():
    assert acdc_base_name("fog/val/G/G_frame_000130_rgb_anon.png") == "G_frame_000130"
    assert acdc_base_name("fog/val_ref/G/G_frame_000130_rgb_ref_anon.png") == "G_frame_000130"
    with pytest.raises(ValueError, match="inatteso"):
        acdc_base_name("fog/val/G/G_frame_000130_rgb.png")


def test_acdc_coppie_e_riferimenti_con_lo_stesso_id(tmp_path, cmap_cityscapes):
    radice = _acdc(tmp_path)
    avverse = AcdcAdapter(radice, "fog", class_map=cmap_cityscapes)
    riferimenti = AcdcAdapter(radice, "fog", reference=True, class_map=cmap_cityscapes)
    campioni = list(avverse.samples())
    assert [c.image_id for c in campioni] == ["S1_frame_000003", "S2_frame_000002"]
    (persona,) = campioni[0].ground_truth
    assert persona.box == (1, 2, 4, 6) and persona.label == "person"
    rif = list(riferimenti.samples())
    assert [c.image_id for c in rif] == ["S1_frame_000003", "S2_frame_000002"]  # niente neve
    assert rif[0].ground_truth[0].label == "person"  # il ciclista diventa persona
    assert avverse.name == "acdc" and "coppie" in avverse.version and "val_ref" in riferimenti.version


def test_acdc_senza_coppie_e_max_images(tmp_path, cmap_cityscapes):
    radice = _acdc(tmp_path)
    tutte = AcdcAdapter(radice, "fog", paired=False, class_map=cmap_cityscapes)
    assert len(tutte) == 3
    assert "coppie" not in tutte.version
    assert len(AcdcAdapter(radice, "fog", max_images=1, class_map=cmap_cityscapes)) == 1


@pytest.mark.parametrize(
    "argomenti, messaggio",
    [
        ({"condition": "smog"}, "condizione"),
        ({"condition": "fog", "split": "test"}, "suddivisione"),
        ({"condition": "fog", "max_images": 0}, "positivo"),
    ],
)
def test_acdc_argomenti_non_validi(tmp_path, cmap_cityscapes, argomenti, messaggio):
    with pytest.raises(ValueError, match=messaggio):
        AcdcAdapter(_acdc(tmp_path), class_map=cmap_cityscapes, **argomenti)


def test_acdc_condizione_assente_o_senza_riferimenti(tmp_path, cmap_cityscapes):
    radice = _acdc(tmp_path)
    neve = radice / "gt_detection" / "snow" / "instancesonly_snow_val_gt_detection.json"
    _acdc_json(neve, [{"id": 0, "file_name": "fog/val/S1/S1_frame_000003_rgb_anon.png"}], [])
    with pytest.raises(SchemaValidationError, match="nessuna immagine di snow/val"):
        AcdcAdapter(radice, "snow", class_map=cmap_cityscapes)
    _acdc_json(neve, [{"id": 0, "file_name": "snow/val/S5/S5_frame_000001_rgb_anon.png"}], [])
    with pytest.raises(SchemaValidationError, match="riferimento annotato"):
        AcdcAdapter(radice, "snow", class_map=cmap_cityscapes)
    assert len(AcdcAdapter(radice, "snow", paired=False, class_map=cmap_cityscapes)) == 1


def test_acdc_file_mancanti(tmp_path, cmap_cityscapes):
    radice = _acdc(tmp_path)
    with pytest.raises(FileNotFoundError, match="annotazioni COCO"):
        AcdcAdapter(radice, "rain", class_map=cmap_cityscapes)
    (radice / "gt_detection" / "instancesonly_val_gt_ref_detection.json").unlink()
    with pytest.raises(FileNotFoundError, match="riferimenti ACDC"):
        AcdcAdapter(radice, "fog", class_map=cmap_cityscapes)


ACDC = RADICE / "data" / "acdc"


@pytest.mark.skipif(not (ACDC / "rgb_anon" / "fog" / "val").is_dir(), reason=f"ACDC non estratto in {ACDC}")
def test_acdc_vero():
    """Dati veri: 203 coppie di validazione (50 nebbia, 53 notte, 50 pioggia, 50 neve) con gli stessi nomi."""
    cmap = ClassMap.from_directory(RADICE / "configs" / "class_maps")
    attese = {"fog": 50, "night": 53, "rain": 50, "snow": 50}
    for condizione in ACDC_CONDITIONS:
        avverse = AcdcAdapter(ACDC, condizione, class_map=cmap)
        riferimenti = AcdcAdapter(ACDC, condizione, reference=True, class_map=cmap)
        assert len(avverse) == len(riferimenti) == attese[condizione]
        assert sorted(acdc_base_name(i["file_name"]) for i in avverse._images) == sorted(
            acdc_base_name(i["file_name"]) for i in riferimenti._images
        )
    campione = next(avverse.samples())
    assert campione.image.shape == (1080, 1920, 3)
