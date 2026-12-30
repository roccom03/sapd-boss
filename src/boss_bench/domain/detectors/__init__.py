"""Reti di rilevamento dietro l'interfaccia comune :class:`DetectorAdapter` (pattern Adapter).

* :class:`TorchvisionDetector`: Faster R-CNN e SSDlite di torchvision;
* :class:`UltralyticsDetector`: YOLOv8n e YOLO11n di Ultralytics.

Le immagini in ingresso sono ``uint8`` ``(H, W, 3)`` RGB; le uscite sono
:class:`~boss_bench.schema.Detection` con etichette comuni (tabella delle classi).
"""

from boss_bench.domain.detectors.base import (
    COST_STAGES,
    DEFAULT_SCORE_THRESHOLD,
    DetectorAdapter,
    WeightsError,
    check_image,
    check_weights,
    sha256_of,
)
from boss_bench.domain.detectors.torchvision_detector import TorchvisionDetector
from boss_bench.domain.detectors.ultralytics_detector import UltralyticsDetector

__all__ = [
    "COST_STAGES",
    "DEFAULT_SCORE_THRESHOLD",
    "DetectorAdapter",
    "TorchvisionDetector",
    "UltralyticsDetector",
    "WeightsError",
    "check_image",
    "check_weights",
    "sha256_of",
]
