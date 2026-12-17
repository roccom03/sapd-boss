"""Calo relativo di una metrica rispetto al riferimento pulito."""
from __future__ import annotations

import math

from boss_bench._provvisorio import MetricResult
from boss_bench.domain.metrics.base import Metric, PerImage


class RelativeDrop(Metric):
    """Calo relativo ``(pulito - perturbato) / pulito`` di una metrica di base.

    Avvolge la metrica di base con la stessa interfaccia (decorator di una Strategy).
    Un valore positivo è un peggioramento: 0,25 vuol dire il 25% in meno rispetto al
    pulito. Ha senso per metriche in cui più alto è meglio (mAP, richiamo), non per l'ECE.

    Args:
        base: Metrica calcolata sulla condizione perturbata.
        clean_value: Valore della stessa metrica sul riferimento pulito, letto dai risultati.

    Raises:
        ValueError: Se ``clean_value`` è zero o non finito (il calo non è definito).
    """

    def __init__(self, base: Metric, clean_value: float) -> None:
        if not math.isfinite(clean_value) or clean_value == 0:
            raise ValueError(f"RelativeDrop su {base.name}: valore pulito {clean_value!r} non utilizzabile")
        self.base = base
        self.clean_value = clean_value
        self.name = f"RelativeDrop[{base.name}]"
        self.library = base.library

    def compute(self, predictions: PerImage, ground_truth: PerImage) -> MetricResult:
        """Calcola la metrica di base e il suo calo relativo.

        Args:
            predictions: Rilevamenti per immagine nella condizione perturbata.
            ground_truth: Riquadri di riferimento per immagine.

        Returns:
            ``MetricResult("RelativeDrop[<base>]", libreria della base, calo)``.
        """
        value = self.base.compute(predictions, ground_truth).value
        return MetricResult(self.name, self.library, (self.clean_value - value) / self.clean_value)
