"""Errore di calibrazione atteso (ECE) per rilevatori, implementato dal gruppo.

Protocollo (da riportare nel documento di protocollo e nel report):

* **Abbinamento** (Küppers et al., 2020): in ogni immagine i rilevamenti sono ordinati per
  confidenza decrescente; ognuno è abbinato al riquadro di riferimento della stessa classe,
  non ancora abbinato, con IoU massima. È corretto (1) se quella IoU è almeno 0,50,
  altrimenti è un falso positivo (0). I riquadri di riferimento mai abbinati (falsi negativi)
  non entrano nell'ECE, che misura solo l'affidabilità della confidenza dei rilevamenti.
* **Intervalli**: 10 intervalli di uguale ampiezza su [0, 1]; la confidenza 1,0 cade
  nell'ultimo.
* **Formula** (Guo et al., 2017): ``ECE = sum_b (n_b / N) * |acc_b - conf_b|``, con ``acc_b``
  frazione di rilevamenti corretti e ``conf_b`` confidenza media nell'intervallo ``b``.

Se non c'è alcun rilevamento l'ECE non è definito e :meth:`ExpectedCalibrationError.compute`
solleva ``ValueError`` (RNF8: niente valori speciali al posto di un errore).
"""
from __future__ import annotations

import numpy as np

from boss_bench.schema import Detection, MetricResult
from boss_bench.domain.metrics.base import Metric, PerImage, check_inputs, iou


def _greedy_match(
    predictions: list[Detection], ground_truth: list[Detection], iou_threshold: float
) -> list[tuple[Detection, int | None]]:
    """Abbinamento greedy uno a uno: per ogni rilevamento, in ordine di confidenza decrescente,
    l'indice del riquadro di riferimento abbinato oppure ``None``."""
    free = list(range(len(ground_truth)))
    out = []
    for det in sorted(predictions, key=lambda d: d.score, reverse=True):
        best, best_iou = None, 0.0
        for g in free:
            if ground_truth[g].label == det.label:
                v = iou(det.box, ground_truth[g].box)
                if v > best_iou:
                    best, best_iou = g, v
        if best is not None and best_iou >= iou_threshold:
            free.remove(best)
            out.append((det, best))
        else:
            out.append((det, None))
    return out


def match_detections(
    predictions: list[Detection], ground_truth: list[Detection], iou_threshold: float = 0.5
) -> list[tuple[float, bool]]:
    """Abbina i rilevamenti di un'immagine alla verità di riferimento (regola greedy).

    Args:
        predictions: Rilevamenti dell'immagine.
        ground_truth: Riquadri di riferimento dell'immagine.
        iou_threshold: IoU minima perché un rilevamento sia corretto.

    Returns:
        Per ogni rilevamento, in ordine di confidenza decrescente, la coppia
        ``(confidenza, corretto)``.
    """
    return [(det.score, g is not None) for det, g in _greedy_match(predictions, ground_truth, iou_threshold)]


def matched_ground_truth(
    predictions: list[Detection], ground_truth: list[Detection], iou_threshold: float = 0.5
) -> set[int]:
    """Indici dei riquadri di riferimento abbinati a un rilevamento, con la stessa regola di
    :func:`match_detections`.

    Args:
        predictions: Rilevamenti dell'immagine.
        ground_truth: Riquadri di riferimento dell'immagine.
        iou_threshold: IoU minima per l'abbinamento.

    Returns:
        Gli indici in ``ground_truth`` dei riquadri trovati.
    """
    return {g for _, g in _greedy_match(predictions, ground_truth, iou_threshold) if g is not None}


class ExpectedCalibrationError(Metric):
    """ECE dei rilevamenti (vedi il protocollo nel docstring del modulo).

    Args:
        n_bins: Numero di intervalli di confidenza.
        iou_threshold: IoU minima per un rilevamento corretto.

    Raises:
        ValueError: Se ``n_bins`` < 1 o ``iou_threshold`` non è in (0, 1].
    """

    library = "boss"

    def __init__(self, n_bins: int = 10, iou_threshold: float = 0.5) -> None:
        if n_bins < 1 or not 0.0 < iou_threshold <= 1.0:
            raise ValueError(f"parametri ECE non validi: n_bins={n_bins}, iou_threshold={iou_threshold}")
        self.n_bins = n_bins
        self.iou_threshold = iou_threshold
        self.name = f"ECE[{n_bins} bin, IoU>={iou_threshold:.2f}]"

    def compute(self, predictions: PerImage, ground_truth: PerImage) -> MetricResult:
        """Calcola l'ECE.

        Args:
            predictions: Rilevamenti per immagine.
            ground_truth: Riquadri di riferimento per immagine.

        Returns:
            ``MetricResult`` con l'ECE in [0, 1].

        Raises:
            ValueError: Se non c'è alcun rilevamento o una confidenza è fuori da [0, 1].
        """
        check_inputs(predictions, ground_truth)
        pairs = [p for pred, gt in zip(predictions, ground_truth) for p in match_detections(pred, gt, self.iou_threshold)]
        if not pairs:
            raise ValueError(f"{self.name}: nessun rilevamento, l'ECE non è definito")
        conf = np.array([c for c, _ in pairs], dtype=np.float64)
        acc = np.array([ok for _, ok in pairs], dtype=np.float64)
        if conf.min() < 0.0 or conf.max() > 1.0:
            raise ValueError("confidenza fuori da [0, 1]")
        bins = np.minimum((conf * self.n_bins).astype(int), self.n_bins - 1)
        ece = 0.0
        for b in np.unique(bins):
            sel = bins == b
            ece += sel.mean() * abs(acc[sel].mean() - conf[sel].mean())
        return MetricResult(self.name, self.library, float(ece))
