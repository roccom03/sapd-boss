"""Insieme dei risultati di una o più esecuzioni nel formato ``boss.perception/0.1``.

:class:`ResultSet` è ciò che ``Pipeline.run`` restituisce e ciò che ``ReportDirector`` legge.
Un file JSON Lines contiene tre tipi di record, distinti dal campo ``record``:

* ``run``: i metadati di un'esecuzione (:class:`~boss_bench.schema.records.RunMetadata`);
* ``prediction``: i rilevamenti di una rete su un'immagine in una condizione;
* ``metric``: il valore di una metrica in una condizione
  (:class:`~boss_bench.schema.records.MetricResult`).

Una condizione è l'elenco ordinato delle perturbazioni applicate; l'elenco vuoto è il
riferimento pulito. Esempio di riga::

    {"schema":"boss.perception/0.1","record":"metric","run_id":"yolov8n-coco",
     "perturbations":[{"name":"fog","severity":3}],"name":"mAP@.50",
     "library":"torchmetrics","value":0.41}
"""

from __future__ import annotations

import math
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from boss_bench.schema.errors import SchemaValidationError
from boss_bench.schema.jsonl import iter_records, write_records
from boss_bench.schema.records import (
    SCHEMA_VERSION,
    Detection,
    MetricResult,
    RunMetadata,
    condition_label,
    normalize_perturbations,
    perturbations_to_list,
)
from boss_bench.schema.validation import validate_record

Condition = tuple[tuple[str, int], ...]


@dataclass(frozen=True)
class _Prediction:
    run_id: str
    image_id: str
    condition: Condition
    detections: tuple[Detection, ...]
    latency_ms: dict[str, float] | None


@dataclass(frozen=True)
class _Metric:
    run_id: str
    condition: Condition
    result: MetricResult


def _check_latency(latency_ms: Any) -> dict[str, float] | None:
    if latency_ms is None:
        return None
    if not isinstance(latency_ms, dict) or not latency_ms:
        raise SchemaValidationError(
            "atteso un dizionario non vuoto da stadio a millisecondi", field="latency_ms"
        )
    result = {}
    for stage, value in latency_ms.items():
        if not isinstance(stage, str) or not stage.strip():
            raise SchemaValidationError(f"nome di stadio non valido: {stage!r}", field="latency_ms")
        where = f"latency_ms.{stage}"
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise SchemaValidationError(
                f"tipo errato: atteso numero, trovato {type(value).__name__}", field=where
            )
        if not math.isfinite(value) or value < 0:
            raise SchemaValidationError(f"tempo non valido: {value!r}", field=where)
        result[stage] = float(value)
    return result


class ResultSet:
    """Metadati, rilevamenti e metriche di una o più esecuzioni (una per rete e dataset).

    I metodi :meth:`metadata`, :meth:`metric_table` e :meth:`curves` sono quelli che usa
    ``ReportDirector`` (diagramma del Builder). Un insieme può contenere più esecuzioni, così un
    solo report confronta più reti.

    Ogni inserimento è controllato: un ``run_id`` non dichiarato, una metrica o un rilevamento
    ripetuti per la stessa condizione sollevano
    :class:`~boss_bench.schema.errors.SchemaValidationError` (RNF8).

    Example:
        >>> rs = ResultSet()
        >>> rs.add_run(meta)  # doctest: +SKIP
        >>> rs.add_metric(meta.run_id, [("fog", 3)], MetricResult("mAP@.50", "torchmetrics", 0.41))  # doctest: +SKIP
        >>> rs.to_jsonl("results/yolov8n_coco.jsonl")  # doctest: +SKIP
    """

    def __init__(self) -> None:
        self._runs: dict[str, RunMetadata] = {}
        self._predictions: dict[tuple[str, Condition, str], _Prediction] = {}
        self._metrics: dict[tuple[str, Condition, str], _Metric] = {}

    def __len__(self) -> int:
        """Numero di record che l'insieme scrive nel file JSON Lines."""
        return len(self._runs) + len(self._predictions) + len(self._metrics)

    def _require_run(self, run_id: Any) -> str:
        if not isinstance(run_id, str) or run_id not in self._runs:
            raise SchemaValidationError(
                f"run_id {run_id!r} non dichiarato: serve prima un record run con add_run",
                field="run_id",
            )
        return run_id

    def add_run(self, metadata: RunMetadata) -> None:
        """Aggiunge i metadati di un'esecuzione.

        Args:
            metadata: Metadati completi dell'esecuzione.

        Raises:
            SchemaValidationError: Se ``metadata`` non è un :class:`RunMetadata` o il suo
                ``run_id`` è già presente.
        """
        if not isinstance(metadata, RunMetadata):
            raise SchemaValidationError(
                f"atteso RunMetadata, trovato {type(metadata).__name__}"
            )
        if metadata.run_id in self._runs:
            raise SchemaValidationError(
                f"run_id {metadata.run_id!r} già presente", field="run_id"
            )
        self._runs[metadata.run_id] = metadata

    def add_prediction(
        self,
        run_id: str,
        image_id: str,
        perturbations: Iterable[Any],
        detections: Iterable[Detection],
        latency_ms: dict[str, float] | None = None,
    ) -> None:
        """Aggiunge i rilevamenti di una rete su un'immagine in una condizione.

        Args:
            run_id: Esecuzione a cui appartengono, già aggiunta con :meth:`add_run`.
            image_id: Identificativo dell'immagine (``Sample.image_id``).
            perturbations: Condizione: coppie ``(name, severity)`` o dizionari
                ``{"name", "severity"}`` nell'ordine di composizione; vuota per il pulito.
            detections: Rilevamenti della rete, anche nessuno.
            latency_ms: Facoltativo (RNF10): millisecondi per stadio, per esempio
                ``{"inference": 12.3}``.

        Raises:
            SchemaValidationError: Se un argomento non è valido o il rilevamento è già
                presente per la stessa esecuzione, condizione e immagine.
        """
        run_id = self._require_run(run_id)
        if not isinstance(image_id, str) or not image_id.strip():
            raise SchemaValidationError("il testo non può essere vuoto", field="image_id")
        condition = normalize_perturbations(list(perturbations))
        dets = tuple(detections)
        for i, det in enumerate(dets):
            if not isinstance(det, Detection):
                raise SchemaValidationError(
                    f"atteso Detection, trovato {type(det).__name__}", field=f"detections[{i}]"
                )
        key = (run_id, condition, image_id)
        if key in self._predictions:
            raise SchemaValidationError(
                f"rilevamenti già presenti per immagine {image_id!r}, "
                f"condizione {condition_label(condition)} ed esecuzione {run_id!r}",
                field="image_id",
            )
        self._predictions[key] = _Prediction(
            run_id, image_id, condition, dets, _check_latency(latency_ms)
        )

    def add_metric(self, run_id: str, perturbations: Iterable[Any], result: MetricResult) -> None:
        """Aggiunge il valore di una metrica in una condizione.

        Args:
            run_id: Esecuzione a cui appartiene, già aggiunta con :meth:`add_run`.
            perturbations: Condizione, come in :meth:`add_prediction`.
            result: Risultato della metrica.

        Raises:
            SchemaValidationError: Se un argomento non è valido o la stessa metrica è già
                presente per la stessa esecuzione e condizione.
        """
        run_id = self._require_run(run_id)
        condition = normalize_perturbations(list(perturbations))
        if not isinstance(result, MetricResult):
            raise SchemaValidationError(
                f"atteso MetricResult, trovato {type(result).__name__}"
            )
        key = (run_id, condition, result.name)
        if key in self._metrics:
            raise SchemaValidationError(
                f"metrica {result.name!r} già presente per la condizione "
                f"{condition_label(condition)} e l'esecuzione {run_id!r}",
                field="name",
            )
        self._metrics[key] = _Metric(run_id, condition, result)

    def add_metrics(
        self, run_id: str, perturbations: Iterable[Any], results: Iterable[MetricResult]
    ) -> None:
        """Aggiunge più metriche della stessa condizione, per esempio l'uscita di ``Evaluator``.

        Args:
            run_id: Esecuzione a cui appartengono.
            perturbations: Condizione, come in :meth:`add_prediction`.
            results: Risultati delle metriche.

        Raises:
            SchemaValidationError: Come :meth:`add_metric`.
        """
        condition = list(perturbations)
        for result in results:
            self.add_metric(run_id, condition, result)

    def extend(self, other: ResultSet) -> None:
        """Aggiunge a questo insieme tutte le esecuzioni di un altro.

        Serve a unire i risultati di più reti o dataset in un solo report.

        Args:
            other: Insieme da aggiungere; non viene modificato.

        Raises:
            SchemaValidationError: Se un ``run_id`` di ``other`` è già presente.
        """
        if not isinstance(other, ResultSet):
            raise SchemaValidationError(f"atteso ResultSet, trovato {type(other).__name__}")
        for run_id in other._runs:
            if run_id in self._runs:
                raise SchemaValidationError(f"run_id {run_id!r} già presente", field="run_id")
        self._runs.update(other._runs)
        self._predictions.update(other._predictions)
        self._metrics.update(other._metrics)

    def runs(self) -> list[RunMetadata]:
        """Restituisce i metadati delle esecuzioni, nell'ordine di inserimento.

        Returns:
            Lista di :class:`RunMetadata`.
        """
        return list(self._runs.values())

    def metadata(self) -> dict[str, Any]:
        """Restituisce i metadati per il report.

        Returns:
            Dizionario ``{"schema": "boss.perception/0.1", "runs": {run_id: metadati}}``,
            dove i metadati sono quelli di :meth:`RunMetadata.to_dict`.
        """
        return {
            "schema": SCHEMA_VERSION,
            "runs": {run_id: meta.to_dict() for run_id, meta in self._runs.items()},
        }

    def metric_table(self) -> list[dict[str, Any]]:
        """Restituisce tutte le metriche come righe di tabella.

        Returns:
            Una riga per metrica e condizione, nell'ordine di inserimento, con le chiavi
            ``run_id``, ``network``, ``dataset``, ``condition`` (per esempio ``clean`` o
            ``fog@3``), ``perturbations`` (lista di ``{"name", "severity"}``), ``metric``,
            ``library`` e ``value``.
        """
        rows = []
        for item in self._metrics.values():
            meta = self._runs[item.run_id]
            rows.append(
                {
                    "run_id": item.run_id,
                    "network": meta.network,
                    "dataset": meta.dataset,
                    "condition": condition_label(item.condition),
                    "perturbations": perturbations_to_list(item.condition),
                    "metric": item.result.name,
                    "library": item.result.library,
                    "value": item.result.value,
                }
            )
        return rows

    def curves(self) -> list[dict[str, Any]]:
        """Restituisce le curve di degrado: una metrica al crescere dell'intensità.

        Si costruisce una curva per ogni esecuzione, metrica e perturbazione applicata da sola.
        Il riferimento pulito, se presente, è il punto a intensità 0. Le condizioni composte da
        più perturbazioni compaiono solo in :meth:`metric_table`.

        Returns:
            Lista di dizionari con le chiavi ``run_id``, ``network``, ``dataset``, ``metric``,
            ``library``, ``perturbation`` e ``points``: lista di coppie
            ``(severity, value)`` ordinate per intensità.
        """
        groups: dict[tuple[str, str, str], list[tuple[int, float]]] = {}
        clean: dict[tuple[str, str], float] = {}
        libraries: dict[tuple[str, str], str] = {}
        for item in self._metrics.values():
            name = item.result.name
            libraries[(item.run_id, name)] = item.result.library
            if not item.condition:
                clean[(item.run_id, name)] = item.result.value
            elif len(item.condition) == 1:
                perturbation, severity = item.condition[0]
                groups.setdefault((item.run_id, name, perturbation), []).append(
                    (severity, item.result.value)
                )
        curves = []
        for (run_id, name, perturbation), points in groups.items():
            meta = self._runs[run_id]
            if (run_id, name) in clean:
                points = [(0, clean[(run_id, name)]), *points]
            curves.append(
                {
                    "run_id": run_id,
                    "network": meta.network,
                    "dataset": meta.dataset,
                    "metric": name,
                    "library": libraries[(run_id, name)],
                    "perturbation": perturbation,
                    "points": sorted(points),
                }
            )
        return curves

    def predictions(self) -> list[dict[str, Any]]:
        """Restituisce i rilevamenti salvati, nell'ordine di inserimento.

        Returns:
            Lista di dizionari con le chiavi ``run_id``, ``image_id``, ``condition``,
            ``perturbations``, ``detections`` (lista di :class:`Detection`) e ``latency_ms``
            (``None`` se non misurato).
        """
        return [
            {
                "run_id": p.run_id,
                "image_id": p.image_id,
                "condition": condition_label(p.condition),
                "perturbations": perturbations_to_list(p.condition),
                "detections": list(p.detections),
                "latency_ms": dict(p.latency_ms) if p.latency_ms is not None else None,
            }
            for p in self._predictions.values()
        ]

    def records(self) -> Iterator[dict[str, Any]]:
        """Produce i record JSON Lines: prima le esecuzioni, poi rilevamenti e metriche.

        Yields:
            Un dizionario per riga, con i campi ``schema`` e ``record``.
        """
        header = {"schema": SCHEMA_VERSION}
        for meta in self._runs.values():
            yield {**header, "record": "run", **meta.to_dict()}
        for p in self._predictions.values():
            record = {
                **header,
                "record": "prediction",
                "run_id": p.run_id,
                "image_id": p.image_id,
                "perturbations": perturbations_to_list(p.condition),
                "detections": [d.to_dict() for d in p.detections],
            }
            if p.latency_ms is not None:
                record["latency_ms"] = dict(p.latency_ms)
            yield record
        for m in self._metrics.values():
            yield {
                **header,
                "record": "metric",
                "run_id": m.run_id,
                "perturbations": perturbations_to_list(m.condition),
                **m.result.to_dict(),
            }

    def to_jsonl(self, path: str | Path) -> int:
        """Scrive l'insieme in un file JSON Lines UTF-8, validando ogni record (RNF5).

        Args:
            path: File di destinazione; viene sovrascritto se esiste.

        Returns:
            Il numero di record scritti.

        Raises:
            SchemaValidationError: Se l'insieme è vuoto o un record non è valido; in quel
                caso il file non viene scritto.
        """
        if not self._runs:
            raise SchemaValidationError("insieme vuoto: serve almeno un record run", path=path)

        def checked() -> Iterator[dict[str, Any]]:
            for number, record in enumerate(self.records(), start=1):
                validate_record(record, line=number, path=path)
                yield record

        return write_records(path, checked())

    @classmethod
    def from_jsonl(cls, path: str | Path) -> ResultSet:
        """Legge e valida un file JSON Lines ``boss.perception/0.1``.

        Args:
            path: File da leggere.

        Returns:
            L'insieme letto.

        Raises:
            FileNotFoundError: Se il file non esiste.
            SchemaValidationError: Al primo problema, con file, riga e campo. Nessun record
                non valido viene saltato.
        """
        result = cls()
        count = 0
        for number, record in iter_records(path):
            count = number
            validate_record(record, line=number, path=path)
            try:
                result._add_record(record)
            except SchemaValidationError as err:
                raise err.located(line=number, path=path) from err
        if count == 0:
            raise SchemaValidationError("file vuoto: serve almeno un record run", path=path)
        return result

    def _add_record(self, record: dict[str, Any]) -> None:
        kind = record["record"]
        if kind == "run":
            fields = {k: v for k, v in record.items() if k not in ("schema", "record")}
            self.add_run(RunMetadata.from_dict(fields))
        elif kind == "prediction":
            detections = []
            for i, data in enumerate(record["detections"]):
                try:
                    detections.append(Detection.from_dict(data))
                except SchemaValidationError as err:
                    raise err.located(field_prefix=f"detections[{i}]") from err
            self.add_prediction(
                record["run_id"],
                record["image_id"],
                record["perturbations"],
                detections,
                record.get("latency_ms"),
            )
        else:
            result = MetricResult(record["name"], record["library"], record["value"])
            self.add_metric(record["run_id"], record["perturbations"], result)
