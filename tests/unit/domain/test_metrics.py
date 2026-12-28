"""Test dello Strategy delle metriche con valori calcolati a mano (RNF2, RNF4, RNF8)."""
import math

import pytest

from boss_bench.schema import Detection, MetricResult
from boss_bench.domain.evaluation import Evaluator
from boss_bench.domain.metrics import (
    REGISTRY,
    ExpectedCalibrationError,
    MapAt50,
    MapAt50_95,
    Metric,
    MetricRegistry,
    RecallBySize,
    RelativeDrop,
    iou,
    match_detections,
)


def gt(box, label="chair"):
    return Detection(tuple(box), label, 1.0)


def det(box, score, label="chair"):
    return Detection(tuple(box), label, score)


# Un riquadro di 10x10 (oggetto piccolo) e una predizione con IoU 0,62.
GT_A = [[gt((0, 0, 10, 10))]]
PRED_IOU_062 = [[det((0, 0, 10, 6.2), 0.9)]]


def test_iou_by_hand():
    assert iou((0, 0, 10, 10), (0, 0, 10, 6.2)) == pytest.approx(0.62)
    assert iou((0, 0, 10, 10), (20, 20, 30, 30)) == 0.0
    assert iou((0, 0, 10, 10), (5, 0, 15, 10)) == pytest.approx(50 / 150)


def test_map50_and_map50_95_are_different():
    """IoU 0,62 supera le soglie 0,50, 0,55 e 0,60 su dieci: mAP@.50 = 1, mAP@[.5:.95] = 3/10."""
    r50 = MapAt50().compute(PRED_IOU_062, GT_A)
    r = MapAt50_95().compute(PRED_IOU_062, GT_A)
    assert (r50.name, r50.library, r50.value) == ("mAP@.50", "torchmetrics", pytest.approx(1.0))
    assert (r.name, r.library, r.value) == ("mAP@[.5:.95]", "torchmetrics", pytest.approx(0.3))


def test_map50_false_positive_ranked_first():
    """FP con 0,9 poi TP con 0,8: precisione 0,5 per ogni richiamo, AP interpolata = 0,5."""
    preds = [[det((50, 50, 60, 60), 0.9), det((0, 0, 10, 10), 0.8)]]
    assert MapAt50().compute(preds, GT_A).value == pytest.approx(0.5)


def test_map50_mean_over_classes():
    """Classe a perfetta (AP 1), classe b mancata (AP 0): media 0,5."""
    truth = [[gt((0, 0, 10, 10), "a"), gt((20, 20, 30, 30), "b")]]
    preds = [[det((0, 0, 10, 10), 0.9, "a"), det((60, 60, 70, 70), 0.9, "b")]]
    assert MapAt50().compute(preds, truth).value == pytest.approx(0.5)


def test_map_over_two_images():
    truth = [[gt((0, 0, 10, 10))], [gt((0, 0, 10, 10))]]
    preds = [[det((0, 0, 10, 10), 0.9)], []]
    # un solo TP su due oggetti, precisione 1 fino a richiamo 0,5: AP = 51/101
    assert MapAt50().compute(preds, truth).value == pytest.approx(51 / 101)


def test_recall_by_size():
    small = RecallBySize("small").compute(PRED_IOU_062, GT_A)
    assert small.name == "AR@[.5:.95]_small" and small.value == pytest.approx(0.3)
    with pytest.raises(ValueError, match="mar_large"):
        RecallBySize("large").compute(PRED_IOU_062, GT_A)  # nessun oggetto grande
    with pytest.raises(ValueError):
        RecallBySize("huge")


def test_matching_rule():
    truth = [gt((0, 0, 10, 10)), gt((20, 0, 30, 10), "table")]
    preds = [
        det((0, 0, 10, 10), 0.6),  # TP
        det((0, 0, 10, 10), 0.9),  # TP, ma prende il riquadro perché ha confidenza maggiore
        det((20, 0, 30, 10), 0.7),  # stessa posizione, classe diversa: FP
    ]
    assert match_detections(preds, truth) == [(0.9, True), (0.7, False), (0.6, False)]


def test_ece_by_hand():
    """Img1: 0,95 TP e 0,95 FP (intervallo 9: acc 0,5, conf 0,95). Img2: 0,25 TP (acc 1).
    ECE = 2/3 * 0,45 + 1/3 * 0,75 = 0,55."""
    truth = [[gt((0, 0, 10, 10))], [gt((0, 0, 10, 10))]]
    preds = [[det((0, 0, 10, 10), 0.95), det((40, 40, 50, 50), 0.95)], [det((0, 0, 10, 10), 0.25)]]
    r = ExpectedCalibrationError().compute(preds, truth)
    assert r.library == "boss" and r.name == "ECE[10 bin, IoU>=0.50]"
    assert r.value == pytest.approx(0.55)


def test_ece_perfect_and_undefined():
    assert ExpectedCalibrationError().compute([[det((0, 0, 10, 10), 1.0)]], GT_A).value == pytest.approx(0.0)
    with pytest.raises(ValueError, match="nessun rilevamento"):
        ExpectedCalibrationError().compute([[]], GT_A)
    with pytest.raises(ValueError):
        ExpectedCalibrationError().compute([[det((0, 0, 10, 10), 1.5)]], GT_A)


def test_relative_drop_by_hand():
    drop = RelativeDrop(MapAt50(), clean_value=0.8)
    r = drop.compute([[det((50, 50, 60, 60), 0.9), det((0, 0, 10, 10), 0.8)]], GT_A)  # mAP@.50 = 0,5
    assert r.name == "RelativeDrop[mAP@.50]" and r.library == "torchmetrics"
    assert r.value == pytest.approx((0.8 - 0.5) / 0.8)
    for bad in (0.0, math.nan):
        with pytest.raises(ValueError):
            RelativeDrop(MapAt50(), bad)


def test_input_errors():
    with pytest.raises(ValueError):
        MapAt50().compute([[]], [[], []])
    with pytest.raises(ValueError):
        MapAt50().compute([[]], [[]])  # nessuna verità di riferimento


def test_evaluator_with_registry():
    ev = Evaluator([REGISTRY.create("map50"), REGISTRY.create("ece"), REGISTRY.create("recall_by_size", size="small")])
    names = [r.name for r in ev.evaluate(PRED_IOU_062, GT_A)]
    assert names == ["mAP@.50", "ECE[10 bin, IoU>=0.50]", "AR@[.5:.95]_small"]
    with pytest.raises(ValueError):
        Evaluator([])


def test_new_metric_without_touching_code():
    """RNF4: una metrica fittizia registrata al volo funziona con Evaluator."""

    class CountDetections(Metric):
        name, library = "count", "test"

        def compute(self, predictions, ground_truth):
            return MetricResult(self.name, self.library, float(sum(map(len, predictions))))

    reg = MetricRegistry()
    reg.register("count", CountDetections)
    assert Evaluator([reg.create("count")]).evaluate(PRED_IOU_062, GT_A)[0].value == 1.0
    with pytest.raises(KeyError):
        reg.create("map50")
    with pytest.raises(ValueError):
        reg.register("count", CountDetections)
    with pytest.raises(TypeError):
        reg.register("x", int)


def test_coco_evaluation_shared_between_metrics(monkeypatch):
    """Più metriche COCO sugli stessi rilevamenti eseguono pycocotools una volta sola."""
    import boss_bench.domain.metrics.coco as coco

    calls = []
    original = coco.MeanAveragePrecision

    def counting(*args, **kwargs):
        calls.append(1)
        return original(*args, **kwargs)

    monkeypatch.setattr(coco, "MeanAveragePrecision", counting)
    monkeypatch.setattr(coco, "_last", {})
    preds = [[det((0, 0, 10, 10), 0.9)]]
    Evaluator([MapAt50(), MapAt50_95(), RecallBySize("small")]).evaluate(preds, GT_A)
    assert len(calls) == 1
    preds[0].append(det((50, 50, 60, 60), 0.95))  # ingressi cambiati: nuova valutazione
    assert MapAt50().compute(preds, GT_A).value == pytest.approx(0.5)
    assert len(calls) == 2


def test_recall_per_nome_dal_yaml():
    # Il livello applicativo crea le metriche solo dal nome (create(name)).
    r = REGISTRY.create("recall_small").compute(PRED_IOU_062, GT_A)
    assert (r.name, r.value) == ("AR@[.5:.95]_small", pytest.approx(0.3))


# Metriche per dimensione e quota di mancati (ostacoli vicini, ACDC)

from boss_bench.domain.metrics import MapAt50BySize, MapAt50Large, MissRate, matched_ground_truth  # noqa: E402

GRANDE_1 = (0, 0, 200, 100)  # 20000 px², oltre 96²
GRANDE_2 = (300, 0, 500, 100)
PICCOLO = (600, 0, 610, 10)  # 100 px²


def test_map50_large_e_ap_a_iou_050():
    """IoU 0,62 sull'oggetto grande: AP@.50 grandi = 1 (non 0,3 come la media .5:.95)."""
    truth = [[gt(GRANDE_1), gt(PICCOLO)]]
    preds = [[det((0, 0, 200, 62), 0.9)]]
    r = MapAt50BySize("large").compute(preds, truth)
    assert (r.name, r.library, r.value) == ("mAP@.50_large", "torchmetrics", pytest.approx(1.0))
    assert MapAt50BySize("small").compute(preds, truth).value == pytest.approx(0.0)
    with pytest.raises(ValueError, match="non è definita"):
        MapAt50BySize("medium").compute(preds, truth)
    with pytest.raises(ValueError, match="size"):
        MapAt50BySize("huge")


def test_map50_large_ignora_previsioni_fuori_fascia_non_abbinate():
    """Come la valutazione COCO per fascia: un falso positivo piccolo non pesa sui grandi.

    La previsione piccola ha punteggio più alto di quella giusta: contata come falso
    positivo porterebbe l'AP a 0,5, come succede sull'AP di tutte le aree. Un falso
    positivo grande invece pesa anche sulla fascia dei grandi.
    """
    truth = [[gt(GRANDE_1)]]
    piccola_sbagliata = [[det(PICCOLO, 0.95), det(GRANDE_1, 0.9)]]
    assert MapAt50BySize("large").compute(piccola_sbagliata, truth).value == pytest.approx(1.0)
    assert MapAt50().compute(piccola_sbagliata, truth).value == pytest.approx(0.5)
    grande_sbagliata = [[det(GRANDE_2, 0.95), det(GRANDE_1, 0.9)]]
    assert MapAt50BySize("large").compute(grande_sbagliata, truth).value == pytest.approx(0.5)


def test_map50_large_non_definita_senza_oggetti_grandi():
    with pytest.raises(ValueError, match="non è definita"):
        MapAt50Large().compute([[det(PICCOLO, 0.9)]], [[gt(PICCOLO)]])


def test_miss_rate_filtra_per_area_solo_gli_oggetti_annotati():
    """Una previsione sotto 96x96 trova un oggetto grande; il contrario non crea oggetti grandi."""
    grande = (0, 0, 100, 100)  # 10000 px², appena sopra 96² = 9216
    sotto_soglia = (0, 0, 95, 95)  # 9025 px², IoU 0,90 con il grande
    r = MissRate("large").compute([[det(sotto_soglia, 0.9)]], [[gt(grande)]])
    assert r.value == 0.0
    with pytest.raises(ValueError, match="nessun oggetto"):
        MissRate("large").compute([[det(grande, 0.9)]], [[gt(sotto_soglia)]])


def test_miss_rate_estremi_delle_fasce_inclusi_come_pycocotools():
    """Un oggetto di area esattamente 32² o 96² conta in entrambe le fasce vicine, come nella mAP per fascia."""
    confine_32, confine_96 = (0, 0, 32, 32), (0, 0, 96, 96)
    for riquadro, fasce in ((confine_32, ("small", "medium")), (confine_96, ("medium", "large"))):
        for fascia in fasce:
            assert MissRate(fascia).compute([[]], [[gt(riquadro)]]).value == 1.0, fascia
            trovato = MapAt50BySize(fascia).compute([[det(riquadro, 0.9)]], [[gt(riquadro)]])
            assert trovato.value == pytest.approx(1.0), fascia
    with pytest.raises(ValueError, match="nessun oggetto"):
        MissRate("large").compute([[]], [[gt(confine_32)]])


def test_miss_rate_soglia_operativa():
    """Due grandi: uno trovato a 0,9, l'altro solo a 0,2 (sotto 0,25); il piccolo non conta."""
    truth = [[gt(GRANDE_1), gt(GRANDE_2), gt(PICCOLO)]]
    preds = [[det(GRANDE_1, 0.9), det(GRANDE_2, 0.2)]]
    r = MissRate("large").compute(preds, truth)
    assert (r.name, r.library, r.value) == (
        "MissRate[large, score>=0.25, IoU>=0.50]", "boss", pytest.approx(0.5)
    )
    assert MissRate("large", score_threshold=0.1).compute(preds, truth).value == 0.0
    assert MissRate("small").compute(preds, truth).value == 1.0


def test_miss_rate_classe_sbagliata_e_uno_a_uno():
    truth = [[gt(GRANDE_1), gt(GRANDE_1)]]  # due oggetti sovrapposti
    assert MissRate("large").compute([[det(GRANDE_1, 0.9)]], truth).value == pytest.approx(0.5)
    sbagliata = [[det(GRANDE_1, 0.9, label="table")]]
    assert MissRate("large").compute(sbagliata, [[gt(GRANDE_1)]]).value == 1.0


def test_miss_rate_non_definita_e_parametri():
    with pytest.raises(ValueError, match="nessun oggetto"):
        MissRate("large").compute([[det(PICCOLO, 0.9)]], [[gt(PICCOLO)]])
    for kwargs in ({"size": "huge"}, {"size": "large", "score_threshold": 1.5}, {"size": "large", "iou_threshold": 0}):
        with pytest.raises(ValueError):
            MissRate(**kwargs)


def test_matched_ground_truth_come_match_detections():
    truth = [gt(GRANDE_1), gt(GRANDE_2)]
    preds = [det(GRANDE_2, 0.8), det((0, 0, 10, 10), 0.9)]
    assert matched_ground_truth(preds, truth) == {1}
    assert match_detections(preds, truth) == [(0.9, False), (0.8, True)]


def test_metriche_nuove_per_nome_dal_yaml():
    truth = [[gt(GRANDE_1)]]
    preds = [[det(GRANDE_1, 0.9)]]
    assert REGISTRY.create("map50_large").compute(preds, truth).value == pytest.approx(1.0)
    assert REGISTRY.create("miss_rate_large").compute(preds, truth).value == 0.0
