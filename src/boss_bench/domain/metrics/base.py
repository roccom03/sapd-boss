"""Strategy delle metriche: interfaccia comune e controlli sugli ingressi."""
from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Sequence

from boss_bench._provvisorio import Detection, MetricResult

#: Rilevamenti di un insieme di immagini: una lista per immagine, nello stesso ordine
#: per predizioni e verità di riferimento.
PerImage = Sequence[Sequence[Detection]]


class Metric(ABC):
    """Interfaccia (Strategy) di ogni metrica.

    Attributes:
        name: Nome esatto della metrica, riportato nel report (RNF2).
        library: Libreria che calcola il valore.
    """

    name: str
    library: str

    @abstractmethod
    def compute(self, predictions: PerImage, ground_truth: PerImage) -> MetricResult:
        """Calcola la metrica su un insieme di immagini.

        Args:
            predictions: Per ogni immagine, i rilevamenti della rete.
            ground_truth: Per ogni immagine, i riquadri di riferimento, nello stesso ordine.

        Returns:
            Il risultato con nome, libreria e valore.
        """


def check_inputs(predictions: PerImage, ground_truth: PerImage) -> None:
    """Controlla che predizioni e verità di riferimento siano allineate per immagine.

    Args:
        predictions: Rilevamenti per immagine.
        ground_truth: Riquadri di riferimento per immagine.

    Raises:
        ValueError: Se il numero di immagini differisce o non c'è alcun riquadro di
            riferimento.
    """
    if len(predictions) != len(ground_truth):
        raise ValueError(f"{len(predictions)} immagini di predizioni ma {len(ground_truth)} di verità di riferimento")
    if not any(len(g) for g in ground_truth):
        raise ValueError("nessun riquadro di riferimento: la metrica non è definita")


def iou(a: Sequence[float], b: Sequence[float]) -> float:
    """Intersezione su unione di due riquadri ``[x1, y1, x2, y2]``.

    Args:
        a: Primo riquadro.
        b: Secondo riquadro.

    Returns:
        IoU in [0, 1]; 0 se l'unione ha area nulla.
    """
    w = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    h = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = w * h
    union = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / union if union > 0 else 0.0
