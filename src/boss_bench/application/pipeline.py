"""Pipeline: legge, perturba, rileva e valuta una condizione (pattern Command, ruolo Receiver)."""

from __future__ import annotations

import zlib
from collections.abc import Iterable, Sequence
from typing import Any, Protocol

import numpy as np

from boss_bench.data.adapters import DatasetAdapter
from boss_bench.domain.detectors import COST_STAGES, DetectorAdapter, check_image
from boss_bench.schema import (
    Detection,
    MetricResult,
    ResultSet,
    RunMetadata,
    SchemaValidationError,
    condition_label,
    normalize_perturbations,
)


class Perturbation(Protocol):
    """Contratto delle perturbazioni (implementate nel livello di dominio)."""

    def apply(self, image: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        """Restituisce l'immagine perturbata, senza modificare quella ricevuta."""


class Evaluator(Protocol):
    """Contratto dell'Evaluator (implementato nel livello di dominio)."""

    def evaluate(
        self, predictions: Sequence[Sequence[Detection]], ground_truth: Sequence[Sequence[Detection]]
    ) -> Sequence[MetricResult]:
        """Calcola le metriche; una lista di rilevamenti per immagine, stesso ordine."""


def image_rng(seed: int, condition: tuple[tuple[str, int], ...], image_id: str) -> np.random.Generator:
    """Generatore casuale di un'immagine in una condizione (RNF1).

    Dipende solo da seme, condizione e immagine, non dall'ordine di elaborazione: la stessa
    immagine riceve la stessa perturbazione anche se si cambia ``max_images`` o si aggiunge
    un'altra condizione.

    Args:
        seed: Seme dell'esperimento.
        condition: Condizione normalizzata.
        image_id: Identificativo dell'immagine.

    Returns:
        Un generatore NumPy indipendente.
    """
    label = condition_label(condition).encode("utf-8")
    return np.random.default_rng([seed, zlib.crc32(label), zlib.crc32(image_id.encode("utf-8"))])


def latency_summary(latencies: Sequence[dict[str, float]]) -> list[MetricResult]:
    """Riassume i millisecondi per stadio di una condizione (RNF10).

    Args:
        latencies: Un dizionario per immagine, come quelli di
            :meth:`DetectorAdapter.predict_timed`.

    Returns:
        La mediana di ogni stadio e del totale (``latency_ms_median_<stadio>``) e il 95°
        percentile del totale (``latency_ms_p95_total``), calcolati con NumPy.

    Raises:
        ValueError: Se non ci sono misure.
    """
    if not latencies:
        raise ValueError("nessuna misura di latenza da riassumere")
    results = []
    for stage in (*COST_STAGES, "total"):
        values = np.array([lat[stage] for lat in latencies])
        results.append(MetricResult(f"latency_ms_median_{stage}", "numpy", float(np.median(values))))
    total = np.array([lat["total"] for lat in latencies])
    results.append(MetricResult("latency_ms_p95_total", "numpy", float(np.percentile(total, 95))))
    return results


class Pipeline:
    """Esegue una rete su un dataset in una condizione e raccoglie rilevamenti e metriche.

    Per ogni immagine: perturbazione (se c'è) con un generatore che dipende da seme,
    condizione e immagine, inferenza, registrazione dei rilevamenti. Alla fine l'Evaluator
    (se c'è) riceve predizioni e verità di riferimento, una lista per immagine nello stesso
    ordine. Il file dei risultati contiene tutti i rilevamenti, mentre l'Evaluator riceve solo
    quelli delle classi che il dataset annota (:attr:`DatasetAdapter.annotated_classes`).
    """

    def run(
        self,
        dataset: DatasetAdapter,
        perturbation: Perturbation | None,
        detector: DetectorAdapter,
        evaluator: Evaluator | None,
        *,
        run: RunMetadata,
        condition: Iterable[Any] = (),
        seed: int,
        results: ResultSet | None = None,
        measure_cost: bool = False,
    ) -> ResultSet:
        """Esegue la condizione e restituisce i risultati.

        Args:
            dataset: Dataset da leggere.
            perturbation: Perturbazione della condizione; ``None`` per il riferimento pulito.
            detector: Rete da valutare.
            evaluator: Calcolo delle metriche; ``None`` per registrare solo i rilevamenti.
            run: Metadati dell'esecuzione.
            condition: Condizione come coppie ``(nome, intensità)``, nell'ordine di
                composizione; vuota per il pulito.
            seed: Seme dell'esperimento.
            results: Insieme a cui aggiungere i risultati, che contiene già ``run``; se
                ``None`` se ne crea uno nuovo con ``run``.
            measure_cost: Se vero, ogni predizione registra i millisecondi per stadio della
                rete nel campo ``latency_ms`` e la condizione riceve le metriche di
                :func:`latency_summary` (RNF10). La perturbazione resta fuori dalla misura.

        Returns:
            L'insieme dei risultati con questa condizione.

        Raises:
            ValueError: Se la condizione è vuota con una perturbazione o viceversa, o se il
                dataset non ha immagini.
            SchemaValidationError: Se la perturbazione restituisce un'immagine non valida o
                un risultato non rispetta il formato.
        """
        condition = normalize_perturbations(list(condition))
        if bool(condition) != (perturbation is not None):
            raise ValueError(
                f"condizione {condition_label(condition)} incoerente con la perturbazione {perturbation!r}"
            )
        if results is None:
            results = ResultSet()
            results.add_run(run)
        predictions: list[list[Detection]] = []
        ground_truth: list[list[Detection]] = []
        latencies: list[dict[str, float]] = []
        for sample in dataset.samples():
            image = sample.image
            if perturbation is not None:
                original_shape = image.shape
                image = perturbation.apply(image.copy(), image_rng(seed, condition, sample.image_id))
                check_image(image)
                if image.shape != original_shape:
                    raise SchemaValidationError(
                        f"la perturbazione {condition_label(condition)} ha cambiato la forma "
                        f"dell'immagine {sample.image_id}: {original_shape} -> {image.shape}"
                    )
            if measure_cost:
                detections, latency = detector.predict_timed(image)
                latencies.append(latency)
            else:
                detections, latency = detector.predict(image), None
            results.add_prediction(run.run_id, sample.image_id, condition, detections, latency_ms=latency)
            predictions.append(detections)
            ground_truth.append(list(sample.ground_truth))
        if not predictions:
            raise ValueError(f"il dataset {dataset.name!r} non ha restituito immagini")
        if evaluator is not None:
            annotated = dataset.annotated_classes
            evaluated = [[d for d in image if d.label in annotated] for image in predictions]
            results.add_metrics(run.run_id, condition, evaluator.evaluate(evaluated, ground_truth))
        if measure_cost:
            results.add_metrics(run.run_id, condition, latency_summary(latencies))
        return results
