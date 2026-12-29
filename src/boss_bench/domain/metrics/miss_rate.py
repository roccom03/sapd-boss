"""Quota di oggetti mancati a una soglia operativa di confidenza, implementata dal gruppo.

Per BOSS l'errore pericoloso è l'ostacolo che il dispositivo non segnala. Le metriche COCO
mediano su tutte le soglie di confidenza; questa conta invece gli oggetti che la rete non
trova quando il dispositivo tiene solo i rilevamenti sopra una soglia fissa.

Protocollo (da riportare nel documento di protocollo e nel report):

* **Soglia operativa**: si tengono i rilevamenti con confidenza almeno ``score_threshold``
  (predefinita 0,25, la soglia di confidenza predefinita di ``predict`` in Ultralytics).
* **Abbinamento**: come per l'ECE (:func:`~boss_bench.domain.metrics.calibration.match_detections`),
  greedy per confidenza decrescente, uno a uno, stessa classe, IoU almeno ``iou_threshold``.
  L'abbinamento usa tutti i riquadri di riferimento, di ogni dimensione.
* **Conteggio**: tra i riquadri di riferimento della fascia scelta (dimensioni COCO, calcolate
  sull'area del riquadro: piccoli fino a 32² pixel, medi da 32² a 96², grandi da 96² in su)
  si conta la quota di quelli non abbinati. Come in pycocotools gli estremi sono inclusi:
  un oggetto di area esattamente 32² o 96² appartiene a entrambe le fasce vicine.

Se non c'è alcun oggetto della fascia la metrica non è definita e :meth:`MissRate.compute`
solleva ``ValueError`` (RNF8).
"""
from __future__ import annotations

from boss_bench.schema import Detection, MetricResult
from boss_bench.domain.metrics.base import Metric, PerImage, check_inputs
from boss_bench.domain.metrics.calibration import matched_ground_truth

#: Fasce di area COCO in pixel quadrati: ``[minimo, massimo]``, estremi inclusi come in
#: pycocotools (``COCOeval.evaluateImg`` ignora un oggetto solo se l'area è fuori dall'intervallo).
SIZE_RANGES = {
    "small": (0.0, 32.0**2),
    "medium": (32.0**2, 96.0**2),
    "large": (96.0**2, float("inf")),
}


def in_size_range(area: float, size: str) -> bool:
    """Dice se un'area cade nella fascia COCO ``size``, estremi inclusi.

    Args:
        area: Area del riquadro in pixel quadrati.
        size: ``"small"``, ``"medium"`` o ``"large"``.

    Returns:
        ``True`` se ``minimo <= area <= massimo``.

    Raises:
        KeyError: Se ``size`` non è una fascia di :data:`SIZE_RANGES`.
    """
    low, high = SIZE_RANGES[size]
    return low <= area <= high


def box_area(det: Detection) -> float:
    """Area del riquadro ``xyxy`` in pixel quadrati.

    Args:
        det: Rilevamento o oggetto annotato.

    Returns:
        L'area, 0 per un riquadro degenere.
    """
    x1, y1, x2, y2 = det.box
    return max(0.0, x2 - x1) * max(0.0, y2 - y1)


class MissRate(Metric):
    """Quota di oggetti di una fascia di dimensione non trovati alla soglia operativa.

    Vedi il protocollo nel docstring del modulo. Più bassa è, meglio è.

    Args:
        size: ``"small"``, ``"medium"`` o ``"large"``.
        score_threshold: Confidenza minima dei rilevamenti tenuti, in [0, 1].
        iou_threshold: IoU minima per abbinare un rilevamento a un oggetto, in (0, 1].

    Raises:
        ValueError: Se un parametro non è valido.
    """

    library = "boss"

    def __init__(self, size: str, score_threshold: float = 0.25, iou_threshold: float = 0.5) -> None:
        if size not in SIZE_RANGES:
            raise ValueError(f"size deve essere uno tra {tuple(SIZE_RANGES)}, non {size!r}")
        if not 0.0 <= score_threshold <= 1.0 or not 0.0 < iou_threshold <= 1.0:
            raise ValueError(
                f"parametri non validi: score_threshold={score_threshold}, iou_threshold={iou_threshold}"
            )
        self.size = size
        self.score_threshold = score_threshold
        self.iou_threshold = iou_threshold
        self.name = f"MissRate[{size}, score>={score_threshold:.2f}, IoU>={iou_threshold:.2f}]"

    def compute(self, predictions: PerImage, ground_truth: PerImage) -> MetricResult:
        """Calcola la quota di oggetti mancati.

        Args:
            predictions: Rilevamenti per immagine.
            ground_truth: Riquadri di riferimento per immagine.

        Returns:
            ``MetricResult`` con valore in [0, 1].

        Raises:
            ValueError: Se non ci sono oggetti della fascia scelta.
        """
        check_inputs(predictions, ground_truth)
        total = missed = 0
        for preds, gts in zip(predictions, ground_truth):
            kept = [d for d in preds if d.score >= self.score_threshold]
            found = matched_ground_truth(kept, gts, self.iou_threshold)
            for i, g in enumerate(gts):
                if in_size_range(box_area(g), self.size):
                    total += 1
                    missed += i not in found
        if total == 0:
            raise ValueError(f"{self.name} non è definita: nessun oggetto della fascia {self.size!r}")
        return MetricResult(self.name, self.library, missed / total)


class MissRateLarge(MissRate):
    """:class:`MissRate` per gli oggetti grandi con i parametri predefiniti, creabile dal solo nome nel YAML."""

    def __init__(self) -> None:
        super().__init__("large")
