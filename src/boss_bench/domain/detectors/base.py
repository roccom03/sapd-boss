"""Interfaccia comune delle reti di rilevamento (pattern Adapter, ruolo Target).

Ogni rete riceve un'immagine ``uint8`` ``(H, W, 3)`` RGB, come quella di
:class:`~boss_bench.schema.Sample`, e restituisce una lista di
:class:`~boss_bench.schema.Detection` con coordinate in pixel dell'immagine originale ed
etichette già convertite nello spazio comune dalla :class:`~boss_bench.data.ClassMap`.

Per misurare il costo (RNF10) :meth:`DetectorAdapter.predict_timed` restituisce anche i
millisecondi di ogni stadio. Gli stadi sono gli stessi per tutte le reti: ``preprocess`` è
la conversione dell'immagine fatta dal banco, ``model`` la chiamata alla libreria della rete
(con il ridimensionamento e la NMS che la libreria fa al suo interno), ``postprocess`` la
lettura dell'uscita, la soglia e la conversione delle classi; ``total`` è l'intera chiamata.
"""

from __future__ import annotations

import hashlib
import time
from abc import ABC, abstractmethod
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import Any

import numpy as np

from boss_bench.data.class_map import ClassMap
from boss_bench.schema import Detection, SchemaValidationError

#: Soglia di confidenza predefinita; il protocollo di valutazione può cambiarla.
DEFAULT_SCORE_THRESHOLD = 0.05

#: Lato dell'immagine nera usata per il riscaldamento.
WARMUP_IMAGE_SIZE = 320

#: Stadi misurati da :meth:`DetectorAdapter.predict_timed`, nell'ordine in cui avvengono.
COST_STAGES = ("preprocess", "model", "postprocess")


class WeightsError(RuntimeError):
    """File dei pesi mancante o diverso da quello atteso (RNF1)."""


def sha256_of(path: str | Path) -> str:
    """Calcola l'hash SHA-256 di un file.

    Args:
        path: File da leggere.

    Returns:
        L'hash in esadecimale minuscolo.
    """
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def check_weights(path: str | Path, sha256: str | None) -> Path:
    """Controlla che il file dei pesi esista e, se dato, che abbia l'hash atteso.

    Args:
        path: File dei pesi.
        sha256: Hash SHA-256 atteso; ``None`` per saltare il confronto.

    Returns:
        Il percorso del file.

    Raises:
        WeightsError: Se il file non esiste o l'hash non coincide.
    """
    path = Path(path)
    if not path.is_file():
        raise WeightsError(
            f"file dei pesi non trovato: {path} (scaricarlo con scripts/scarica_pesi.py)"
        )
    if sha256 is not None:
        found = sha256_of(path)
        if found != sha256.lower():
            raise WeightsError(f"hash SHA-256 di {path} diverso da quello atteso: {found} != {sha256}")
    return path


def check_image(image: Any) -> np.ndarray:
    """Controlla che l'immagine sia ``uint8`` ``(H, W, 3)`` non vuota.

    Args:
        image: Immagine da controllare.

    Returns:
        La stessa immagine.

    Raises:
        SchemaValidationError: Se tipo, forma o dimensioni non sono quelli attesi.
    """
    if not isinstance(image, np.ndarray):
        raise SchemaValidationError(
            f"tipo errato: atteso numpy.ndarray, trovato {type(image).__name__}", field="image"
        )
    if image.dtype != np.uint8:
        raise SchemaValidationError(
            f"tipo dei pixel errato: atteso uint8, trovato {image.dtype}", field="image"
        )
    if image.ndim != 3 or image.shape[2] != 3 or image.shape[0] == 0 or image.shape[1] == 0:
        raise SchemaValidationError(
            f"forma errata: attesa (H, W, 3) non vuota, trovata {image.shape}", field="image"
        )
    return image


class DetectorAdapter(ABC):
    """Rete di rilevamento vista dal banco: ``predict`` e ``metadata`` (RNF3).

    Args:
        network: Nome della rete, per esempio ``yolov8n``.
        network_version: Versione o file dei pesi.
        class_map: Tabella delle classi.
        class_source: Sorgente delle etichette della rete nella tabella, per esempio ``coco``.
        score_threshold: Confidenza minima dei riquadri restituiti, in ``[0, 1]``.
        device: Dispositivo PyTorch, per esempio ``cpu`` o ``cuda``.

    Raises:
        ValueError: Se la soglia è fuori da ``[0, 1]`` o un nome è vuoto.
        UnmappedClassError: Se ``class_source`` non ha una tabella.
    """

    def __init__(
        self,
        *,
        network: str,
        network_version: str,
        class_map: ClassMap,
        class_source: str,
        score_threshold: float = DEFAULT_SCORE_THRESHOLD,
        device: str = "cpu",
    ) -> None:
        for name, value in (("network", network), ("network_version", network_version)):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{name} deve essere un testo non vuoto, trovato {value!r}")
        if not 0.0 <= score_threshold <= 1.0:
            raise ValueError(f"score_threshold fuori da [0, 1]: {score_threshold}")
        class_map.labels(class_source)  # errore esplicito subito se la sorgente manca
        self.network = network
        self.network_version = network_version
        self.class_map = class_map
        self.class_source = class_source
        self.score_threshold = float(score_threshold)
        self.device = device
        self.warmup_iterations = 0
        self._stage_ns: dict[str, int] | None = None

    @abstractmethod
    def _raw_predict(self, image: np.ndarray) -> list[tuple[tuple[float, float, float, float], str, float]]:
        """Esegue la rete e restituisce riquadri con etichette native della rete.

        Args:
            image: Immagine ``uint8`` ``(H, W, 3)`` RGB, già controllata.

        Returns:
            Terne ``(box, etichetta nativa, punteggio)`` con ``box`` in pixel dell'immagine
            originale, ``[x1, y1, x2, y2]``.
        """

    @abstractmethod
    def _describe(self) -> dict[str, Any]:
        """Restituisce i campi di :meth:`metadata` propri della rete.

        Returns:
            Almeno ``input_resolution``, ``runtime``, ``preprocessing`` e
            ``postprocessing``.
        """

    @contextmanager
    def _stage(self, name: str) -> Iterator[None]:
        """Misura uno stadio di :meth:`predict_timed`; fuori dalla misura non fa nulla.

        Le sottoclassi racchiudono qui la preparazione dell'ingresso (``preprocess``), la
        chiamata alla rete (``model``) e la lettura dell'uscita (``postprocess``). Su CUDA
        attende la fine dei calcoli prima di fermare il cronometro, perché le chiamate sono
        asincrone.

        Args:
            name: Uno degli stadi di :data:`COST_STAGES`.

        Raises:
            ValueError: Se ``name`` non è uno stadio noto.
        """
        if name not in COST_STAGES:
            raise ValueError(f"stadio sconosciuto {name!r}: attesi {COST_STAGES}")
        if self._stage_ns is None:
            yield
            return
        start = time.perf_counter_ns()
        try:
            yield
        finally:
            self._synchronize()
            self._stage_ns[name] += time.perf_counter_ns() - start

    def _synchronize(self) -> None:
        """Attende la fine dei calcoli sul dispositivo, se sono asincroni (CUDA)."""
        if str(self.device).startswith("cuda"):
            import torch

            torch.cuda.synchronize(self.device)

    def predict_timed(self, image: np.ndarray) -> tuple[list[Detection], dict[str, float]]:
        """Come :meth:`predict`, ma misura anche il tempo di ogni stadio (RNF10).

        Args:
            image: Immagine ``uint8`` ``(H, W, 3)`` RGB.

        Returns:
            I rilevamenti e i millisecondi per stadio: le chiavi di :data:`COST_STAGES` e
            ``total``, l'intera chiamata.

        Raises:
            RuntimeError: Se la rete non misura lo stadio ``model``.
            SchemaValidationError: Come :meth:`predict`.
            UnmappedClassError: Come :meth:`predict`.
        """
        self._stage_ns = dict.fromkeys(COST_STAGES, 0)
        try:
            start = time.perf_counter_ns()
            detections = self.predict(image)
            self._synchronize()
            total = time.perf_counter_ns() - start
            stages = self._stage_ns
        finally:
            self._stage_ns = None
        if stages["model"] == 0:
            raise RuntimeError(f"{type(self).__name__} non misura lo stadio 'model' in _raw_predict")
        latency = {name: ns / 1e6 for name, ns in stages.items()}
        latency["total"] = total / 1e6
        return detections, latency

    def predict(self, image: np.ndarray) -> list[Detection]:
        """Rileva gli oggetti in un'immagine.

        I riquadri sotto ``score_threshold`` e quelli di classi escluse dalla tabella
        (``null``) si scartano; una classe assente dalla tabella interrompe l'esecuzione.

        Args:
            image: Immagine ``uint8`` ``(H, W, 3)`` RGB.

        Returns:
            Rilevamenti con etichette comuni, in ordine di punteggio decrescente.

        Raises:
            SchemaValidationError: Se l'immagine o un riquadro prodotto non sono validi.
            UnmappedClassError: Se la rete produce una classe assente dalla tabella.
        """
        with self._stage("preprocess"):
            check_image(image)
        raw = self._raw_predict(image)
        with self._stage("postprocess"):
            detections = []
            for box, native_label, score in raw:
                if score < self.score_threshold:
                    continue
                common = self.class_map.to_common(self.class_source, native_label)
                if common is None:
                    continue
                detections.append(Detection(box=box, label=common, score=score))
            detections.sort(key=lambda d: d.score, reverse=True)
        return detections

    def warmup(self, iterations: int) -> None:
        """Esegue inferenze su un'immagine nera prima delle misure (RNF3).

        Args:
            iterations: Numero di inferenze, ``>= 0``.

        Raises:
            ValueError: Se ``iterations`` è negativo.
        """
        if iterations < 0:
            raise ValueError(f"iterations deve essere >= 0, trovato {iterations}")
        image = np.zeros((WARMUP_IMAGE_SIZE, WARMUP_IMAGE_SIZE, 3), dtype=np.uint8)
        for _ in range(iterations):
            self._raw_predict(image)
        self.warmup_iterations += iterations

    def metadata(self) -> dict[str, Any]:
        """Descrive la rete e il protocollo con cui gira (RNF3).

        Returns:
            Dizionario con ``network``, ``network_version``, ``input_resolution``,
            ``runtime``, ``preprocessing``, ``postprocessing``, ``warmup_iterations``,
            ``score_threshold``, ``class_source`` e ``device``. I primi campi hanno gli stessi
            nomi di :class:`~boss_bench.schema.RunMetadata`.
        """
        described = self._describe()
        missing = {"input_resolution", "runtime", "preprocessing", "postprocessing"} - set(
            described
        )
        if missing:
            raise RuntimeError(f"{type(self).__name__}._describe() non dichiara {sorted(missing)}")
        return {
            "network": self.network,
            "network_version": self.network_version,
            **described,
            "warmup_iterations": self.warmup_iterations,
            "score_threshold": self.score_threshold,
            "class_source": self.class_source,
            "device": self.device,
        }
