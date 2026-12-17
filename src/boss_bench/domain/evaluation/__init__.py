"""Valutazione: il Context dello Strategy delle metriche."""
from __future__ import annotations

from boss_bench._provvisorio import MetricResult
from boss_bench.domain.metrics import Metric
from boss_bench.domain.metrics.base import PerImage


class Evaluator:
    """Applica una lista di metriche agli stessi rilevamenti, senza sapere quali siano.

    Args:
        metrics: Metriche da calcolare, per esempio create con ``metrics.REGISTRY``.

    Raises:
        ValueError: Se la lista è vuota.
    """

    def __init__(self, metrics: list[Metric]) -> None:
        if not metrics:
            raise ValueError("Evaluator richiede almeno una metrica")
        self.metrics = list(metrics)

    def evaluate(self, predictions: PerImage, ground_truth: PerImage) -> list[MetricResult]:
        """Calcola tutte le metriche.

        Args:
            predictions: Rilevamenti per immagine.
            ground_truth: Riquadri di riferimento per immagine, nello stesso ordine.

        Returns:
            Un ``MetricResult`` per metrica, nell'ordine della lista.
        """
        return [m.compute(predictions, ground_truth) for m in self.metrics]


__all__ = ["Evaluator"]
