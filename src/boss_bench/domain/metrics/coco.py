"""Metriche COCO calcolate con TorchMetrics (``MeanAveragePrecision``, backend pycocotools).

Protocollo comune: riquadri ``xyxy`` in pixel, al più 100 rilevamenti per immagine e per
classe (il limite ``maxDets`` di pycocotools), dimensioni degli oggetti secondo COCO (piccoli sotto 32² pixel,
medi fino a 96², grandi oltre). Le etichette testuali sono convertite in interi con lo stesso
dizionario per predizioni e verità di riferimento.
"""
from __future__ import annotations

import torch
from torchmetrics.detection import MeanAveragePrecision

from boss_bench.schema import Detection, MetricResult
from boss_bench.domain.metrics.base import Metric, PerImage, check_inputs


# Ultimo risultato, per non rieseguire pycocotools quando più metriche COCO dello stesso
# Evaluator ricevono gli stessi rilevamenti. La chiave è il contenuto (Detection è immutabile),
# quindi una lista modificata tra due chiamate non riusa un risultato vecchio.
_last: dict[tuple[float, ...] | None, tuple[tuple, dict[str, float]]] = {}


def coco_eval(
    predictions: PerImage, ground_truth: PerImage, iou_thresholds: tuple[float, ...] | None = None
) -> dict[str, float]:
    """Esegue la valutazione COCO di TorchMetrics, riusando l'ultimo risultato se gli ingressi sono uguali.

    Args:
        predictions: Rilevamenti per immagine.
        ground_truth: Riquadri di riferimento per immagine.
        iou_thresholds: Soglie di IoU; ``None`` per quelle COCO (da 0,50 a 0,95). Con
            ``(0.5,)`` le chiavi per dimensione (``map_large`` e simili) sono AP@.50.

    Returns:
        Il dizionario di ``MeanAveragePrecision.compute()`` con valori ``float``
        (chiavi ``map``, ``map_50``, ``mar_100``, ``mar_small`` e così via).
    """
    check_inputs(predictions, ground_truth)
    key = (tuple(map(tuple, predictions)), tuple(map(tuple, ground_truth)))
    cached = _last.get(iou_thresholds)
    if cached is not None and cached[0] == key:
        return dict(cached[1])
    labels = sorted({d.label for img in (*predictions, *ground_truth) for d in img})
    index = {label: i for i, label in enumerate(labels)}

    def to_dict(dets: list[Detection], with_scores: bool) -> dict[str, torch.Tensor]:
        out = {
            "boxes": torch.tensor([list(d.box) for d in dets], dtype=torch.float32).reshape(-1, 4),
            "labels": torch.tensor([index[d.label] for d in dets], dtype=torch.int64),
        }
        if with_scores:
            out["scores"] = torch.tensor([d.score for d in dets], dtype=torch.float32)
        return out

    metric = MeanAveragePrecision(
        iou_type="bbox",
        box_format="xyxy",
        backend="pycocotools",
        iou_thresholds=list(iou_thresholds) if iou_thresholds is not None else None,
    )
    metric.update([to_dict(p, True) for p in predictions], [to_dict(g, False) for g in ground_truth])
    result = {k: float(v) for k, v in metric.compute().items() if v.numel() == 1}
    _last[iou_thresholds] = (key, result)
    return dict(result)


def _value(result: dict[str, float], key: str) -> float:
    # TorchMetrics usa -1 quando la grandezza non è definita (per esempio nessun oggetto
    # piccolo). Lo schema accetta solo valori finiti e una metrica non calcolabile deve
    # fermare l'esecuzione con un messaggio esplicito (RNF8), quindi si solleva un errore.
    v = result[key]
    if v == -1.0:
        raise ValueError(f"{key} non è definita su questi dati (TorchMetrics ha restituito -1)")
    return v


class MapAt50(Metric):
    """mAP con soglia di IoU 0,50 (``map_50`` di TorchMetrics), media sulle classi."""

    name = "mAP@.50"
    library = "torchmetrics"

    def compute(self, predictions: PerImage, ground_truth: PerImage) -> MetricResult:
        """Calcola mAP@.50.

        Args:
            predictions: Rilevamenti per immagine.
            ground_truth: Riquadri di riferimento per immagine.

        Returns:
            ``MetricResult("mAP@.50", "torchmetrics", valore)``.
        """
        return MetricResult(self.name, self.library, _value(coco_eval(predictions, ground_truth), "map_50"))


class MapAt50_95(Metric):
    """mAP mediata sulle soglie di IoU da 0,50 a 0,95 con passo 0,05 (``map`` di TorchMetrics).

    Da non confondere con :class:`MapAt50` (RNF2).
    """

    name = "mAP@[.5:.95]"
    library = "torchmetrics"

    def compute(self, predictions: PerImage, ground_truth: PerImage) -> MetricResult:
        """Calcola mAP@[.5:.95].

        Args:
            predictions: Rilevamenti per immagine.
            ground_truth: Riquadri di riferimento per immagine.

        Returns:
            ``MetricResult("mAP@[.5:.95]", "torchmetrics", valore)``.
        """
        return MetricResult(self.name, self.library, _value(coco_eval(predictions, ground_truth), "map"))


class RecallBySize(Metric):
    """Richiamo medio per dimensione degli oggetti (``mar_small``/``mar_medium``/``mar_large``).

    È il richiamo medio COCO: mediato sulle soglie di IoU da 0,50 a 0,95 e sulle classi, con
    al più 100 rilevamenti per immagine e per classe. Se non ci sono oggetti di quella dimensione la
    metrica non è definita e :meth:`compute` solleva ``ValueError``.

    Args:
        size: ``"small"``, ``"medium"`` o ``"large"``.

    Raises:
        ValueError: Se ``size`` non è una delle tre dimensioni.
    """

    library = "torchmetrics"
    SIZES = ("small", "medium", "large")

    def __init__(self, size: str) -> None:
        if size not in self.SIZES:
            raise ValueError(f"size deve essere uno tra {self.SIZES}, non {size!r}")
        self.size = size
        self.name = f"AR@[.5:.95]_{size}"

    def compute(self, predictions: PerImage, ground_truth: PerImage) -> MetricResult:
        """Calcola il richiamo medio per la dimensione scelta.

        Args:
            predictions: Rilevamenti per immagine.
            ground_truth: Riquadri di riferimento per immagine.

        Returns:
            ``MetricResult("AR@[.5:.95]_<size>", "torchmetrics", valore)``.
        """
        result = coco_eval(predictions, ground_truth)
        return MetricResult(self.name, self.library, _value(result, f"mar_{self.size}"))


class RecallSmall(RecallBySize):
    """:class:`RecallBySize` per gli oggetti piccoli, creabile dal solo nome nel YAML."""

    def __init__(self) -> None:
        super().__init__("small")


class RecallMedium(RecallBySize):
    """:class:`RecallBySize` per gli oggetti medi, creabile dal solo nome nel YAML."""

    def __init__(self) -> None:
        super().__init__("medium")


class RecallLarge(RecallBySize):
    """:class:`RecallBySize` per gli oggetti grandi, creabile dal solo nome nel YAML."""

    def __init__(self) -> None:
        super().__init__("large")


class MapAt50BySize(Metric):
    """AP con soglia di IoU 0,50 per dimensione degli oggetti, media sulle classi.

    È la valutazione COCO ristretta a una fascia di area (piccoli sotto 32² pixel, medi fino
    a 96², grandi oltre): i riquadri di riferimento fuori fascia sono ignorati, e così i
    rilevamenti fuori fascia non abbinati. Serve quando due insiemi di annotazioni hanno quote
    diverse di oggetti piccoli, come le immagini avverse di ACDC e i loro riferimenti, e la
    mAP complessiva confronterebbe compiti diversi. Se non ci sono oggetti di quella
    dimensione la metrica non è definita e :meth:`compute` solleva ``ValueError``.

    Args:
        size: ``"small"``, ``"medium"`` o ``"large"``.

    Raises:
        ValueError: Se ``size`` non è una delle tre dimensioni.
    """

    library = "torchmetrics"
    SIZES = ("small", "medium", "large")

    def __init__(self, size: str) -> None:
        if size not in self.SIZES:
            raise ValueError(f"size deve essere uno tra {self.SIZES}, non {size!r}")
        self.size = size
        self.name = f"mAP@.50_{size}"

    def compute(self, predictions: PerImage, ground_truth: PerImage) -> MetricResult:
        """Calcola la AP@.50 per la dimensione scelta.

        Args:
            predictions: Rilevamenti per immagine.
            ground_truth: Riquadri di riferimento per immagine.

        Returns:
            ``MetricResult("mAP@.50_<size>", "torchmetrics", valore)``.
        """
        result = coco_eval(predictions, ground_truth, iou_thresholds=(0.5,))
        return MetricResult(self.name, self.library, _value(result, f"map_{self.size}"))


class MapAt50Large(MapAt50BySize):
    """:class:`MapAt50BySize` per gli oggetti grandi, creabile dal solo nome nel YAML."""

    def __init__(self) -> None:
        super().__init__("large")
