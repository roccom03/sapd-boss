"""Test delle reti di rilevamento: interfaccia comune, conversioni ed errori espliciti."""

from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest
import torch
import yaml

from boss_bench.data import ClassMap, UnmappedClassError
from boss_bench.domain.detectors import (
    COST_STAGES,
    DetectorAdapter,
    TorchvisionDetector,
    UltralyticsDetector,
    WeightsError,
    check_weights,
    sha256_of,
)
from boss_bench.domain.detectors.torchvision_detector import build_model, coco_categories
from boss_bench.schema import Detection, SchemaValidationError

RADICE = Path(__file__).resolve().parents[3]
CLASS_MAPS = RADICE / "configs" / "class_maps"


@pytest.fixture
def cmap() -> ClassMap:
    return ClassMap({"finta": {"gatto": "cat", "cane": "dog", "N/A": None}})


@pytest.fixture
def immagine() -> np.ndarray:
    return np.zeros((48, 64, 3), dtype=np.uint8)


class ReteFinta(DetectorAdapter):
    """Rete con uscite fissate, per provare la logica comune di DetectorAdapter."""

    def __init__(self, uscite, descrizione=None, **kwargs):
        kwargs.setdefault("network", "finta")
        kwargs.setdefault("network_version", "v0")
        kwargs.setdefault("class_source", "finta")
        super().__init__(**kwargs)
        self.uscite = uscite
        self.chiamate = 0
        self.descrizione = descrizione or {
            "input_resolution": "64x48",
            "runtime": "nessuno",
            "preprocessing": "nessuno",
            "postprocessing": "nessuno",
        }

    def _raw_predict(self, image):
        self.chiamate += 1
        return self.uscite

    def _describe(self):
        return dict(self.descrizione)


# DetectorAdapter


def test_predict_converte_filtra_e_ordina(cmap, immagine):
    rete = ReteFinta(
        [
            ((0, 0, 10, 10), "gatto", 0.4),
            ((1, 1, 5, 5), "cane", 0.9),
            ((2, 2, 3, 3), "gatto", 0.01),  # sotto la soglia
            ((2, 2, 3, 3), "N/A", 0.99),  # classe esclusa
        ],
        class_map=cmap,
        score_threshold=0.05,
    )
    risultato = rete.predict(immagine)
    assert risultato == [
        Detection(box=(1, 1, 5, 5), label="dog", score=0.9),
        Detection(box=(0, 0, 10, 10), label="cat", score=0.4),
    ]


def test_predict_classe_non_mappata_interrompe(cmap, immagine):
    rete = ReteFinta([((0, 0, 1, 1), "giraffa", 0.9)], class_map=cmap)
    with pytest.raises(UnmappedClassError):
        rete.predict(immagine)


def test_predict_riquadro_non_valido_interrompe(cmap, immagine):
    rete = ReteFinta([((5, 0, 1, 1), "gatto", 0.9)], class_map=cmap)
    with pytest.raises(SchemaValidationError):
        rete.predict(immagine)


@pytest.mark.parametrize(
    "sbagliata",
    [
        np.zeros((4, 4, 3), dtype=np.float32),
        np.zeros((4, 4), dtype=np.uint8),
        np.zeros((4, 4, 4), dtype=np.uint8),
        np.zeros((0, 4, 3), dtype=np.uint8),
        [[0, 0, 0]],
    ],
)
def test_predict_immagine_non_valida(cmap, sbagliata):
    rete = ReteFinta([], class_map=cmap)
    with pytest.raises(SchemaValidationError):
        rete.predict(sbagliata)
    assert rete.chiamate == 0


def test_metadata_e_riscaldamento(cmap):
    rete = ReteFinta([], class_map=cmap, score_threshold=0.3)
    rete.warmup(3)
    assert rete.chiamate == 3
    meta = rete.metadata()
    assert meta["network"] == "finta"
    assert meta["network_version"] == "v0"
    assert meta["warmup_iterations"] == 3
    assert meta["score_threshold"] == 0.3
    assert meta["class_source"] == "finta"
    assert meta["device"] == "cpu"
    for campo in ("input_resolution", "runtime", "preprocessing", "postprocessing"):
        assert meta[campo]


def test_riscaldamento_negativo(cmap):
    with pytest.raises(ValueError):
        ReteFinta([], class_map=cmap).warmup(-1)


def test_metadata_incompleti_errore(cmap):
    rete = ReteFinta([], descrizione={"runtime": "x"}, class_map=cmap)
    with pytest.raises(RuntimeError, match="input_resolution"):
        rete.metadata()


@pytest.mark.parametrize(
    "kwargs",
    [{"score_threshold": -0.1}, {"score_threshold": 1.5}, {"network": ""}, {"network_version": " "}],
)
def test_parametri_non_validi(cmap, kwargs):
    with pytest.raises(ValueError):
        ReteFinta([], class_map=cmap, **kwargs)


def test_sorgente_delle_classi_assente(cmap):
    with pytest.raises(UnmappedClassError):
        ReteFinta([], class_map=cmap, class_source="coco")


# Verifica dei pesi


def test_check_weights(tmp_path):
    file = tmp_path / "pesi.bin"
    file.write_bytes(b"boss")
    assert check_weights(file, sha256_of(file)) == file
    assert check_weights(file, None) == file
    with pytest.raises(WeightsError, match="hash"):
        check_weights(file, "0" * 64)
    with pytest.raises(WeightsError, match="non trovato"):
        check_weights(tmp_path / "manca.bin", None)


# TorchvisionDetector


class ModelloTorchvisionFinto(torch.nn.Module):
    """Sostituto di un modello torchvision con uscita fissata."""

    def __init__(self, uscita):
        super().__init__()
        self.uscita = uscita
        self.score_thresh = 0.0
        self.ricevuto = None

    def forward(self, immagini):
        self.ricevuto = immagini
        return [self.uscita]


def _uscita(boxes, labels, scores):
    return {
        "boxes": torch.tensor(boxes, dtype=torch.float32),
        "labels": torch.tensor(labels, dtype=torch.int64),
        "scores": torch.tensor(scores, dtype=torch.float32),
    }


def _torchvision_finto(uscita, cmap, categorie=("__background__", "gatto", "N/A", "cane")):
    modello = ModelloTorchvisionFinto(uscita)
    rete = TorchvisionDetector(
        modello,
        architecture="ssdlite320_mobilenet_v3_large",
        categories=categorie,
        network="finta",
        network_version="v0",
        class_map=cmap,
        class_source="finta",
        score_threshold=0.2,
    )
    return rete, modello


def test_torchvision_conversione(cmap):
    rete, modello = _torchvision_finto(
        _uscita([[1, 2, 3, 4], [0, 0, 9, 9], [5, 5, 6, 6]], [3, 1, 2], [0.9, 0.5, 0.8]), cmap
    )
    immagine = np.full((48, 64, 3), 255, dtype=np.uint8)
    risultato = rete.predict(immagine)
    assert [d.label for d in risultato] == ["dog", "cat"]
    assert [d.box for d in risultato] == [(1, 2, 3, 4), (0, 0, 9, 9)]
    assert [d.score for d in risultato] == pytest.approx([0.9, 0.5])
    (tensore,) = modello.ricevuto
    assert tensore.shape == (3, 48, 64)
    assert tensore.dtype == torch.float32
    assert float(tensore.max()) == 1.0
    assert modello.score_thresh == 0.2


def test_torchvision_indice_fuori_dalle_categorie(cmap):
    rete, _ = _torchvision_finto(_uscita([[0, 0, 1, 1]], [7], [0.9]), cmap)
    with pytest.raises(IndexError):
        rete.predict(np.zeros((8, 8, 3), dtype=np.uint8))


def test_torchvision_architettura_non_supportata(cmap):
    with pytest.raises(ValueError):
        build_model("retinanet")
    with pytest.raises(ValueError):
        TorchvisionDetector(
            ModelloTorchvisionFinto({}),
            architecture="retinanet",
            categories=[],
            network="x",
            network_version="v0",
            class_map=cmap,
            class_source="finta",
        )


@pytest.mark.parametrize(
    "architettura", ["fasterrcnn_mobilenet_v3_large_320_fpn", "ssdlite320_mobilenet_v3_large"]
)
def test_torchvision_architettura_reale_senza_pesi(architettura):
    """L'architettura vera, con pesi casuali, produce Detection valide e metadati completi."""
    torch.manual_seed(0)
    rete = TorchvisionDetector(
        build_model(architettura),
        architecture=architettura,
        categories=coco_categories(architettura),
        network=architettura,
        network_version="pesi casuali",
        class_map=ClassMap.from_directory(CLASS_MAPS),
        score_threshold=0.0,
    )
    risultato = rete.predict(np.random.default_rng(0).integers(0, 256, (96, 128, 3), dtype=np.uint8))
    assert all(isinstance(d, Detection) for d in risultato)
    assert all(0 <= d.box[0] <= d.box[2] <= 128 and 0 <= d.box[1] <= d.box[3] <= 96 for d in risultato)
    meta = rete.metadata()
    assert meta["architecture"] == architettura
    assert "PyTorch" in meta["runtime"]
    assert len(coco_categories(architettura)) == 91


# UltralyticsDetector


class YoloFinto:
    """Sostituto di ultralytics.YOLO che registra gli argomenti di predict."""

    def __init__(self, risultati):
        self.risultati = risultati
        self.argomenti = None

    def predict(self, **argomenti):
        self.argomenti = argomenti
        return self.risultati


def _risultato_yolo(xyxy, cls, conf, names):
    boxes = SimpleNamespace(
        xyxy=torch.tensor(xyxy, dtype=torch.float32),
        cls=torch.tensor(cls, dtype=torch.float32),
        conf=torch.tensor(conf, dtype=torch.float32),
    )
    return SimpleNamespace(boxes=boxes, names=names)


def _yolo_finto(risultati, cmap, **kwargs):
    modello = YoloFinto(risultati)
    rete = UltralyticsDetector(
        modello,
        network="yolo_finta",
        network_version="v0",
        class_map=cmap,
        class_source="finta",
        **kwargs,
    )
    return rete, modello


def test_ultralytics_conversione_e_bgr(cmap):
    nomi = {0: "gatto", 1: "cane"}
    rete, modello = _yolo_finto(
        [_risultato_yolo([[1, 2, 3, 4], [5, 6, 7, 8]], [1, 0], [0.7, 0.3], nomi)],
        cmap,
        score_threshold=0.25,
        imgsz=320,
        iou=0.5,
        max_det=10,
    )
    immagine = np.zeros((4, 4, 3), dtype=np.uint8)
    immagine[..., 0] = 200  # canale rosso
    risultato = rete.predict(immagine)
    assert [d.label for d in risultato] == ["dog", "cat"]
    sorgente = modello.argomenti.pop("source")
    assert np.array_equal(sorgente, immagine[..., ::-1])  # passata in BGR
    assert sorgente[..., 2].max() == 200
    assert modello.argomenti == {
        "imgsz": 320,
        "conf": 0.25,
        "iou": 0.5,
        "max_det": 10,
        "device": "cpu",
        "verbose": False,
    }


def test_ultralytics_indice_senza_nome(cmap):
    rete, _ = _yolo_finto([_risultato_yolo([[0, 0, 1, 1]], [5], [0.9], {0: "gatto"})], cmap)
    with pytest.raises(IndexError):
        rete.predict(np.zeros((4, 4, 3), dtype=np.uint8))


def test_ultralytics_numero_di_risultati_errato(cmap):
    rete, _ = _yolo_finto([], cmap)
    with pytest.raises(RuntimeError):
        rete.predict(np.zeros((4, 4, 3), dtype=np.uint8))


@pytest.mark.parametrize("kwargs", [{"imgsz": 0}, {"max_det": 0}, {"iou": 1.5}])
def test_ultralytics_parametri_non_validi(cmap, kwargs):
    with pytest.raises(ValueError):
        _yolo_finto([], cmap, **kwargs)


def test_ultralytics_metadata(cmap):
    rete, _ = _yolo_finto([], cmap, imgsz=320)
    meta = rete.metadata()
    assert meta["input_resolution"].startswith("320")
    assert "Ultralytics" in meta["runtime"]
    assert "BGR" in meta["preprocessing"]


# Pesi veri (solo se scaricati con scripts/scarica_pesi.py)

PESI = yaml.safe_load((RADICE / "configs" / "weights.yaml").read_text(encoding="utf-8"))
MANCANTI = [n for n, v in PESI.items() if not (RADICE / "weights" / v["file"]).is_file()]


def _carica(nome: str, cmap: ClassMap) -> DetectorAdapter:
    voce = PESI[nome]
    percorso = RADICE / "weights" / voce["file"]
    if voce["library"] == "torchvision":
        return TorchvisionDetector.from_file(
            voce["architecture"], percorso, class_map=cmap, sha256=voce["sha256"],
            network=nome, score_threshold=0.5,
        )
    return UltralyticsDetector.from_file(
        percorso, class_map=cmap, sha256=voce["sha256"], network=nome, score_threshold=0.5
    )


@pytest.fixture(scope="module")
def bus() -> np.ndarray:
    import ultralytics
    from PIL import Image

    return np.asarray(Image.open(Path(ultralytics.__file__).parent / "assets" / "bus.jpg").convert("RGB"))


@pytest.mark.skipif(bool(MANCANTI), reason=f"pesi non scaricati: {MANCANTI}")
@pytest.mark.parametrize("nome", sorted(PESI))
def test_pesi_veri_trovano_autobus_e_persone(nome, bus):
    rete = _carica(nome, ClassMap.from_directory(CLASS_MAPS))
    etichette = {d.label for d in rete.predict(bus)}
    assert {"bus", "person"} <= etichette
    assert rete.metadata()["network_version"] == PESI[nome]["file"]


@pytest.mark.skipif(bool(MANCANTI), reason=f"pesi non scaricati: {MANCANTI}")
def test_ultralytics_uguale_alla_lettura_del_file(bus):
    """Con la conversione RGB->BGR i riquadri coincidono con quelli di Ultralytics sul file."""
    import ultralytics

    rete = _carica("yolo11n", ClassMap.from_directory(CLASS_MAPS))
    file = Path(ultralytics.__file__).parent / "assets" / "bus.jpg"
    riferimento = rete.model.predict(str(file), imgsz=640, conf=0.5, iou=0.7, verbose=False)[0]
    attesi = sorted(riferimento.boxes.xyxy.tolist())
    ottenuti = sorted(list(d.box) for d in rete.predict(bus))
    assert np.allclose(attesi, ottenuti)


# Costo per stadio (RNF10)


class ReteFintaMisurata(ReteFinta):
    """Rete finta che dichiara gli stadi come le reti vere."""

    def _raw_predict(self, image):
        with self._stage("preprocess"):
            pass
        with self._stage("model"):
            uscite = super()._raw_predict(image)
        with self._stage("postprocess"):
            return list(uscite)


def test_predict_timed_stessi_rilevamenti_e_tempi_per_stadio(cmap, immagine):
    uscite = [((0, 0, 10, 10), "gatto", 0.4), ((1, 1, 5, 5), "cane", 0.9)]
    rete = ReteFintaMisurata(uscite, class_map=cmap)
    rilevamenti, tempi = rete.predict_timed(immagine)
    assert rilevamenti == rete.predict(immagine)
    assert set(tempi) == {*COST_STAGES, "total"}
    assert all(v >= 0 for v in tempi.values())
    assert sum(tempi[s] for s in COST_STAGES) <= tempi["total"]


def test_predict_timed_senza_stadio_model_si_ferma(cmap, immagine):
    rete = ReteFinta([((0, 0, 10, 10), "gatto", 0.4)], class_map=cmap)
    with pytest.raises(RuntimeError, match="non misura lo stadio 'model'"):
        rete.predict_timed(immagine)
    # dopo l'errore la rete torna a non misurare
    assert rete.predict(immagine)


def test_stadio_sconosciuto(cmap):
    rete = ReteFinta([], class_map=cmap)
    with pytest.raises(ValueError, match="stadio sconosciuto"), rete._stage("inferenza"):
        pass


def test_predict_timed_errore_della_rete_si_propaga(cmap, immagine):
    class Rotta(ReteFinta):
        def _raw_predict(self, image):
            with self._stage("model"):
                raise IndexError("indice fuori dalle categorie")

    rete = Rotta([], class_map=cmap)
    with pytest.raises(IndexError, match="fuori dalle categorie"):
        rete.predict_timed(immagine)
    assert rete._stage_ns is None


@pytest.mark.skipif(bool(MANCANTI), reason=f"pesi non scaricati: {MANCANTI}")
@pytest.mark.parametrize("nome", sorted(PESI))
def test_pesi_veri_misurano_tutti_gli_stadi(nome, bus):
    rete = _carica(nome, ClassMap.from_directory(CLASS_MAPS))
    rilevamenti, tempi = rete.predict_timed(bus)
    assert {"bus", "person"} <= {d.label for d in rilevamenti}
    assert all(tempi[s] > 0 for s in COST_STAGES)
    assert tempi["model"] > tempi["preprocess"]
    assert sum(tempi[s] for s in COST_STAGES) <= tempi["total"]
