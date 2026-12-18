"""Test degli intervalli di confidenza bootstrap."""

import contextlib
import io

import numpy as np
import pytest
from pycocotools.coco import COCO
from pycocotools.cocoeval import COCOeval

from boss_bench.domain.metrics import REGISTRY
from boss_bench.output import ap50, difference_interval, map50_interval, match_image, paired_drop_interval
from boss_bench.schema import Detection

CLASSI = ["auto", "persona", "cane"]


def immagini(seme: int, n: int = 60, recupero: float = 0.7, falsi: int = 10):
    """Verità di riferimento e rilevamenti casuali: una parte degli oggetti è ritrovata con
    un riquadro spostato, più qualche falso positivo."""
    rng = np.random.default_rng(seme)

    def riquadro():
        x, y = rng.uniform(0, 300, 2)
        w, h = rng.uniform(10, 150, 2)
        return (float(x), float(y), float(x + w), float(y + h))

    def sposta(box):
        x1, y1, x2, y2 = (float(v + rng.normal(0, 6)) for v in box)
        return (min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))

    gt = [[Detection(box=riquadro(), label=CLASSI[rng.integers(3)], score=1.0) for _ in range(rng.integers(0, 6))] for _ in range(n)]
    pred = [
        [Detection(box=riquadro(), label=CLASSI[rng.integers(3)], score=float(rng.uniform(0.05, 1))) for _ in range(rng.integers(0, falsi))]
        + [Detection(box=sposta(g.box), label=g.label, score=float(rng.uniform(0.05, 1))) for g in im if rng.random() < recupero]
        for im in gt
    ]
    return pred, gt


@pytest.mark.parametrize("seme", [1, 2, 3])
def test_ap50_coincide_con_la_metrica_torchmetrics(seme):
    pred, gt = immagini(seme)
    atteso = REGISTRY.create("map50").compute(pred, gt).value
    # TorchMetrics passa i riquadri in float32: la differenza resta sotto 1e-3.
    assert ap50([match_image(p, g) for p, g in zip(pred, gt)]) == pytest.approx(atteso, abs=1e-3)


def map50_pycocotools(pred, gt, area=None):
    """mAP@.50 calcolata direttamente con ``COCOeval``, eventualmente per fascia di area."""
    classi = {c: i for i, c in enumerate(CLASSI)}
    xywh = lambda b: [b[0], b[1], b[2] - b[0], b[3] - b[1]]  # noqa: E731
    annotazioni = [
        {"id": k, "image_id": i, "category_id": classi[g.label], "bbox": xywh(g.box),
         "area": xywh(g.box)[2] * xywh(g.box)[3], "iscrowd": 0}
        for k, (i, g) in enumerate(((i, g) for i, im in enumerate(gt) for g in im), start=1)
    ]
    coco = COCO()
    coco.dataset = {"images": [{"id": i} for i in range(len(gt))], "annotations": annotazioni,
                    "categories": [{"id": i} for i in classi.values()]}
    with contextlib.redirect_stdout(io.StringIO()):
        coco.createIndex()
        rilevamenti = coco.loadRes([
            {"image_id": i, "category_id": classi[d.label], "bbox": xywh(d.box), "score": d.score}
            for i, im in enumerate(pred) for d in im
        ])
        valutazione = COCOeval(coco, rilevamenti, "bbox")
        valutazione.params.iouThrs = np.array([0.5])
        if area is not None:
            valutazione.params.areaRng = [list(area)]
            valutazione.params.areaRngLbl = ["fascia"]
        valutazione.evaluate()
        valutazione.accumulate()
    precisione = valutazione.eval["precision"][0, :, :, 0, -1]
    medie = [precisione[:, k].mean() for k in range(precisione.shape[1]) if (precisione[:, k] > -1).all()]
    return float(np.mean(medie))


@pytest.mark.parametrize("area", [None, (96.0**2, 1e10), (0.0, 32.0**2)])
def test_ap50_coincide_con_pycocotools_anche_oltre_100_rilevamenti(area):
    pred, gt = immagini(8, n=40, falsi=400)
    assert max(len(p) for p in pred) > 100
    m = [match_image(p, g, area=area) for p, g in zip(pred, gt)]
    assert ap50(m) == pytest.approx(map50_pycocotools(pred, gt, area), abs=1e-9)


def test_abbinamento_uno_a_uno_e_limite_per_classe():
    gt = [Detection(box=(0, 0, 10, 10), label="auto", score=1.0)]
    doppi = [Detection(box=(0, 0, 10, 10), label="auto", score=s) for s in (0.9, 0.8)]
    m = match_image(doppi, gt)
    assert m.true_positive["auto"].tolist() == [True, False]
    assert len(match_image(doppi * 60, gt).scores["auto"]) == 100


def test_ap50_non_definita_senza_oggetti():
    with pytest.raises(ValueError, match="non è definita"):
        ap50([match_image([], [])])


def test_intervallo_riproducibile_e_contiene_il_valore():
    pred, gt = immagini(4)
    m = [match_image(p, g) for p, g in zip(pred, gt)]
    a = map50_interval(m, resamples=200, seed=7)
    assert a == map50_interval(m, resamples=200, seed=7)
    assert a.low <= a.value <= a.high
    assert a.resamples + a.undefined == 200


def test_ricampionamenti_non_definiti_contati():
    vuota = match_image([], [])
    piena = match_image([Detection(box=(0, 0, 10, 10), label="auto", score=0.9)], [Detection(box=(0, 0, 10, 10), label="auto", score=1.0)])
    a = map50_interval([vuota] * 3 + [piena], resamples=200, seed=0)
    assert a.undefined > 0 and a.resamples + a.undefined == 200


def test_calo_appaiato_per_image_id():
    pred, gt = immagini(5)
    peggio, _ = immagini(5, recupero=0.3)
    pulito = {f"i{k}": match_image(p, g) for k, (p, g) in enumerate(zip(pred, gt))}
    perturbato = {f"i{k}": match_image(p, g) for k, (p, g) in enumerate(zip(peggio, gt))}
    calo = paired_drop_interval(pulito, perturbato, resamples=200)
    assert 0 < calo.low <= calo.value <= calo.high
    with pytest.raises(ValueError, match="non appaiate"):
        paired_drop_interval(pulito, {"altro": perturbato["i0"]})


def test_differenza_indipendente():
    a = [match_image(p, g) for p, g in zip(*immagini(6))]
    b = [match_image(p, g) for p, g in zip(*immagini(7, n=30))]
    d = difference_interval(a, b, resamples=200)
    assert d.value == pytest.approx(ap50(a) - ap50(b))
    assert d.low <= d.high
