"""Classi provvisorie del formato ``boss.perception/0.1``.

DA SOSTITUIRE: Rocco scrive ``Sample``, ``Detection``, ``ResultSet`` e ``MetricResult``
in ``boss_bench.schema`` entro domenica 20/12. Questo modulo ha gli stessi campi dei
contratti in ``docs/prompt/LAVORO_EDOARDO.md``; quando lo schema arriva, basta cambiare
gli import da ``boss_bench._provvisorio`` a ``boss_bench.schema`` e cancellare il file.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np


@dataclass(frozen=True)
class Detection:
    """Un riquadro rilevato o di riferimento.

    Attributes:
        box: Coordinate ``[x1, y1, x2, y2]`` in pixel.
        label: Etichetta comune (dopo ``ClassMap``).
        score: Confidenza in [0, 1]; per la verità di riferimento vale 1.0.
    """

    box: tuple[float, float, float, float]
    label: str
    score: float = 1.0


@dataclass
class Sample:
    """Un'immagine con la sua verità di riferimento.

    Attributes:
        image_id: Identificativo dell'immagine nel dataset.
        image: Immagine RGB ``uint8`` di forma ``(H, W, 3)``.
        ground_truth: Riquadri di riferimento.
    """

    image_id: str
    image: np.ndarray
    ground_truth: list[Detection] = field(default_factory=list)


@dataclass(frozen=True)
class MetricResult:
    """Valore di una metrica con il suo nome esatto e la libreria che la calcola.

    Attributes:
        name: Nome esatto, per esempio ``"mAP@.50"``.
        library: Libreria che calcola il valore, per esempio ``"torchmetrics"``.
        value: Valore; ``nan`` se la metrica non è definita sui dati (vedi la metrica).
    """

    name: str
    library: str
    value: float
