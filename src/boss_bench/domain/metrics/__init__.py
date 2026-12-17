"""Metriche intercambiabili (pattern Strategy).

``REGISTRY`` contiene: ``map50`` (:class:`MapAt50`), ``map50_95`` (:class:`MapAt50_95`),
``recall_by_size`` (:class:`RecallBySize`, parametro ``size``), ``recall_small``,
``recall_medium`` e ``recall_large`` (la stessa metrica con la dimensione già fissata, per i
file YAML che danno solo nomi), ``ece`` (:class:`ExpectedCalibrationError`) e ``relative_drop``
(:class:`RelativeDrop`, parametri ``base`` e ``clean_value``, da usare dopo aver calcolato il
valore pulito).
"""
from boss_bench.domain.metrics.base import Metric, check_inputs, iou
from boss_bench.domain.metrics.calibration import ExpectedCalibrationError, match_detections
from boss_bench.domain.metrics.coco import (
    MapAt50,
    MapAt50_95,
    RecallBySize,
    RecallLarge,
    RecallMedium,
    RecallSmall,
    coco_eval,
)
from boss_bench.domain.metrics.registry import MetricRegistry
from boss_bench.domain.metrics.relative import RelativeDrop

REGISTRY = MetricRegistry()
for _name, _cls in {
    "map50": MapAt50,
    "map50_95": MapAt50_95,
    "recall_by_size": RecallBySize,
    "recall_small": RecallSmall,
    "recall_medium": RecallMedium,
    "recall_large": RecallLarge,
    "ece": ExpectedCalibrationError,
    "relative_drop": RelativeDrop,
}.items():
    REGISTRY.register(_name, _cls)

__all__ = [
    "Metric",
    "MapAt50",
    "MapAt50_95",
    "RecallBySize",
    "RecallSmall",
    "RecallMedium",
    "RecallLarge",
    "ExpectedCalibrationError",
    "RelativeDrop",
    "MetricRegistry",
    "REGISTRY",
    "coco_eval",
    "match_detections",
    "check_inputs",
    "iou",
]
