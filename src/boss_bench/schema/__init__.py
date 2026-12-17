"""Formato comune ``boss.perception/0.1``: classi, lettura, scrittura e validazione.

Contratti condivisi tra i livelli del banco (nomi e campi dei diagrammi in
``docs/latex/figure/src/``):

* :class:`Detection`: ``box`` ``[x1, y1, x2, y2]``, ``label``, ``score``;
* :class:`Sample`: ``image_id``, ``image`` (``uint8``, ``(H, W, 3)``, RGB), ``ground_truth``;
* :class:`MetricResult`: ``name``, ``library``, ``value``;
* :class:`ResultSet`: ``metadata()``, ``metric_table()``, ``curves()``.

I file sono JSON Lines in UTF-8, un record per riga, ciascuno con
``"schema": "boss.perception/0.1"``. :func:`validate_file` controlla un file e solleva
:class:`SchemaValidationError` con riga e campo al primo errore (RNF5, RNF8).
"""

from boss_bench.schema.errors import SchemaValidationError
from boss_bench.schema.jsonl import iter_records, write_records
from boss_bench.schema.records import (
    GROUND_TRUTH_SCORE,
    MAX_SEVERITY,
    MIN_SEVERITY,
    SCHEMA_VERSION,
    Detection,
    MetricResult,
    RunMetadata,
    Sample,
    condition_label,
    normalize_perturbations,
)
from boss_bench.schema.result_set import ResultSet
from boss_bench.schema.validation import load_schema, validate_file, validate_record

__all__ = [
    "GROUND_TRUTH_SCORE",
    "MAX_SEVERITY",
    "MIN_SEVERITY",
    "SCHEMA_VERSION",
    "Detection",
    "MetricResult",
    "ResultSet",
    "RunMetadata",
    "Sample",
    "SchemaValidationError",
    "condition_label",
    "iter_records",
    "load_schema",
    "normalize_perturbations",
    "validate_file",
    "validate_record",
    "write_records",
]
