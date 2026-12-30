"""Esecuzione degli esperimenti con il pattern Command (RNF1, RNF6, RNF7).

* :class:`RunExperiment` (ConcreteCommand) esegue un esperimento e restituisce un
  :class:`RunRecord`;
* :class:`BatchRunner` (Invoker) esegue in ordine i comandi ricevuti e registra ogni
  :class:`RunRecord` nel :class:`RunLog`; un errore interrompe il batch (RNF8); i comandi
  che misurano il costo (RNF10) girano ciascuno in un processo nuovo;
* :class:`Components` raccoglie i registri da cui ``RunExperiment`` crea dataset, reti,
  perturbazioni e metriche.
"""

from __future__ import annotations

import json
import sys
from abc import ABC, abstractmethod
from collections.abc import Callable, Sequence
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, dataclass, field
from multiprocessing import get_context
from pathlib import Path
from typing import Any, Protocol

import torch

from boss_bench.application.config import Condition, ExperimentConfig
from boss_bench.application.environment import git_commit, library_versions, processor_name, seed_everything
from boss_bench.application.pipeline import Evaluator, Perturbation, Pipeline
from boss_bench.application.registries import DatasetRegistry, DetectorRegistry
from boss_bench.data import ClassMap
from boss_bench.data.adapters import IMAGE_DECODING
from boss_bench.domain.evaluation import Evaluator as DomainEvaluator
from boss_bench.domain.metrics import REGISTRY as METRICS
from boss_bench.domain.perturbations import REGISTRY as PERTURBATIONS
from boss_bench.schema import MetricResult, ResultSet, RunMetadata
from boss_bench.schema.records import perturbations_to_list


class PerturbationBuilder(Protocol):
    """Contratto del registro delle perturbazioni (``PerturbationRegistry``)."""

    def build(self, specs: list[dict[str, Any]], seed: int) -> Perturbation:
        """Compone le perturbazioni ``[{name, severity}, ...]`` nell'ordine dato."""


class MetricFactory(Protocol):
    """Contratto del registro delle metriche (``MetricRegistry``)."""

    def create(self, name: str) -> Any:
        """Crea la metrica registrata con ``name``."""


class ComponentNotAvailableError(RuntimeError):
    """Un esperimento chiede perturbazioni o metriche, ma il loro registro non è collegato."""


@dataclass
class Components:
    """Registri da cui ``RunExperiment`` crea gli oggetti di un esperimento (RNF4).

    Perturbazioni e metriche sono facoltative: un esperimento senza perturbazioni e senza
    metriche (per esempio su un dataset a condizioni reali, con le metriche calcolate dopo)
    non le usa.

    Attributes:
        datasets: Registro dei dataset.
        detectors: Registro delle reti.
        perturbations: Registro delle perturbazioni, con ``build(specs, seed)``.
        metrics: Registro delle metriche, con ``create(name)``.
        evaluator_factory: Costruisce l'Evaluator dalla lista delle metriche.
    """

    datasets: DatasetRegistry
    detectors: DetectorRegistry
    perturbations: PerturbationBuilder | None = None
    metrics: MetricFactory | None = None
    evaluator_factory: Callable[[list[Any]], Evaluator] | None = None

    @classmethod
    def from_directory(cls, root: str | Path, **extra: Any) -> Components:
        """Crea i registri con le definizioni del repository.

        Legge ``configs/class_maps/``, ``configs/datasets.yaml`` e ``configs/weights.yaml``;
        i pesi sono in ``weights/``. Perturbazioni e metriche sono quelle del livello di
        dominio (``perturbations.REGISTRY``, ``metrics.REGISTRY`` ed ``Evaluator``), a meno
        che ``extra`` non ne dia altre, per esempio nei test.

        Args:
            root: Radice del repository.
            **extra: ``perturbations``, ``metrics`` ed ``evaluator_factory`` da usare al posto
                di quelli del dominio; ``None`` lascia il registro scollegato.

        Returns:
            I componenti, pronti per :class:`RunExperiment`.

        Raises:
            FileNotFoundError: Se manca un file di configurazione.
            TypeError: Se ``extra`` contiene una chiave diversa dalle tre ammesse.
        """
        unknown = set(extra) - {"perturbations", "metrics", "evaluator_factory"}
        if unknown:
            raise TypeError(f"Components.from_directory: parametri sconosciuti {sorted(unknown)}")
        root = Path(root)
        class_map = ClassMap.from_directory(root / "configs" / "class_maps")
        return cls(
            datasets=DatasetRegistry.from_file(root / "configs" / "datasets.yaml", class_map, root),
            detectors=DetectorRegistry.from_file(root / "configs" / "weights.yaml", class_map, root / "weights"),
            perturbations=extra.get("perturbations", PERTURBATIONS),
            metrics=extra.get("metrics", METRICS),
            evaluator_factory=extra.get("evaluator_factory", DomainEvaluator),
        )

    def perturbation(self, condition: Condition, seed: int) -> Perturbation:
        """Costruisce la perturbazione di una condizione non vuota.

        Args:
            condition: Condizione, cioè le coppie ``(perturbazione, intensità)`` da comporre.
            seed: Seme della perturbazione.

        Returns:
            La perturbazione composta.

        Raises:
            ComponentNotAvailableError: Se il registro delle perturbazioni non è collegato.
        """
        if self.perturbations is None:
            raise ComponentNotAvailableError(
                "l'esperimento chiede perturbazioni, ma il registro delle perturbazioni non è collegato"
            )
        return self.perturbations.build(perturbations_to_list(condition), seed)

    def evaluator(self, names: Sequence[str]) -> Evaluator:
        """Costruisce l'Evaluator con le metriche ``names``.

        Args:
            names: Nomi delle metriche registrate.

        Returns:
            L'Evaluator con le metriche, nell'ordine dato.

        Raises:
            ComponentNotAvailableError: Se il registro delle metriche o l'Evaluator non sono
                collegati.
        """
        if self.metrics is None or self.evaluator_factory is None:
            raise ComponentNotAvailableError(
                "l'esperimento chiede metriche, ma il registro delle metriche o l'Evaluator non sono collegati"
            )
        return self.evaluator_factory([self.metrics.create(name) for name in names])


@dataclass(frozen=True)
class RunRecord:
    """Traccia di un'esecuzione nel registro (RNF1, RNF6).

    Attributes:
        run_id: Identificativo dell'esecuzione nel file dei risultati.
        config_hash: SHA-256 della configurazione dell'esperimento.
        seed: Seme usato.
        commit: Commit Git del codice, con ``-dirty`` se c'erano modifiche non registrate.
        library_versions: Versioni di Python e delle librerie.
        results_path: File JSON Lines dei risultati.
        config: Configurazione completa dell'esperimento.
        detector: Protocollo della rete come lo descrive ``Detector.metadata()``:
            pre e post-elaborazione, soglia di confidenza, origine delle classi e dispositivo,
            che influenzano le metriche ma non hanno un campo nel record ``run`` del formato.
            Vuoto nelle righe del registro scritte prima che il campo esistesse.
    """

    run_id: str
    config_hash: str
    seed: int
    commit: str
    library_versions: dict[str, str]
    results_path: str
    config: dict[str, Any] = field(default_factory=dict)
    detector: dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> dict[str, Any]:
        """Restituisce il record come dizionario serializzabile in JSON."""
        return asdict(self)


class RunLog:
    """Registro delle esecuzioni: un :class:`RunRecord` per riga in un file JSON Lines.

    Args:
        path: File del registro; le righe si aggiungono in coda, quelle esistenti restano.

    Attributes:
        records: I record aggiunti da questo oggetto, in ordine.
    """

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.records: list[RunRecord] = []

    def append(self, record: RunRecord) -> None:
        """Aggiunge un record al file e alla lista.

        Args:
            record: Traccia dell'esecuzione.

        Raises:
            TypeError: Se ``record`` non è un :class:`RunRecord`.
        """
        if not isinstance(record, RunRecord):
            raise TypeError(f"atteso RunRecord, trovato {type(record).__name__}")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8", newline="\n") as file:
            file.write(json.dumps(record.to_dict(), ensure_ascii=False, sort_keys=True) + "\n")
        self.records.append(record)


def peak_memory_mb() -> float:
    """Memoria residente di picco del processo corrente, in MB (RNF10).

    Returns:
        Il massimo della memoria residente dall'avvio del processo: in un processo isolato è
        la memoria che servono a rete, dataset e valutazione.

    Raises:
        RuntimeError: Su un sistema diverso da Linux, macOS e Windows.
    """
    if sys.platform == "win32":
        return _peak_working_set_windows() / 2**20
    import resource

    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if sys.platform == "darwin":
        return peak / 2**20  # byte
    if sys.platform.startswith("linux"):
        return peak / 2**10  # kilobyte
    raise RuntimeError(f"unità di ru_maxrss non nota su {sys.platform}")


def _peak_working_set_windows() -> int:
    """Picco della memoria residente (working set) del processo su Windows, in byte."""
    import ctypes
    from ctypes import wintypes

    class Counters(ctypes.Structure):
        _fields_ = [
            ("cb", wintypes.DWORD),
            ("PageFaultCount", wintypes.DWORD),
            ("PeakWorkingSetSize", ctypes.c_size_t),
            ("WorkingSetSize", ctypes.c_size_t),
            ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
            ("QuotaPagedPoolUsage", ctypes.c_size_t),
            ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
            ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
            ("PagefileUsage", ctypes.c_size_t),
            ("PeakPagefileUsage", ctypes.c_size_t),
        ]

    counters = Counters()
    counters.cb = ctypes.sizeof(Counters)
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    psapi = ctypes.WinDLL("psapi", use_last_error=True)
    # Senza i tipi ctypes passa l'handle del processo a 32 bit e su Windows a 64 bit la chiamata fallisce.
    kernel32.GetCurrentProcess.restype = wintypes.HANDLE
    psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(Counters), wintypes.DWORD]
    psapi.GetProcessMemoryInfo.restype = wintypes.BOOL
    if not psapi.GetProcessMemoryInfo(kernel32.GetCurrentProcess(), ctypes.byref(counters), counters.cb):
        raise OSError(ctypes.get_last_error(), "GetProcessMemoryInfo non riuscita")
    return counters.PeakWorkingSetSize


class Command(ABC):
    """Interfaccia dei comandi eseguiti dal :class:`BatchRunner`."""

    @abstractmethod
    def execute(self) -> RunRecord:
        """Esegue il comando e restituisce la traccia dell'esecuzione."""


class RunExperiment(Command):
    """Esegue un esperimento: una rete su un dataset in tutte le condizioni.

    Crea dataset, rete, perturbazioni ed Evaluator dai registri, scrive i risultati in
    ``<output_dir>/<run_id>.jsonl`` (formato ``boss.perception/0.1``, validato) e
    restituisce il :class:`RunRecord`.

    Args:
        config: Configurazione dell'esperimento.
        pipeline: Pipeline che esegue ogni condizione.
        components: Registri dei componenti.
        root: Radice del repository: serve per il commit e per i percorsi relativi.
    """

    def __init__(self, config: ExperimentConfig, pipeline: Pipeline, components: Components, root: str | Path) -> None:
        self.config = config
        self.pipeline = pipeline
        self.components = components
        self.root = Path(root)

    @property
    def isolated(self) -> bool:
        """Vero se l'esperimento misura il costo e va eseguito in un processo nuovo (RNF10)."""
        return self.config.measure_cost

    @property
    def results_path(self) -> Path:
        """File dei risultati dell'esperimento."""
        output_dir = Path(self.config.output_dir)
        if not output_dir.is_absolute():
            output_dir = self.root / output_dir
        return output_dir / f"{self.config.run_id}.jsonl"

    def execute(self) -> RunRecord:
        """Esegue l'esperimento.

        Returns:
            La traccia dell'esecuzione.

        Raises:
            ComponentNotAvailableError: Se servono perturbazioni o metriche non collegate.
            UnknownComponentError: Se rete, dataset o metrica non esistono.
            SchemaValidationError: Se un risultato non rispetta il formato.
        """
        config = self.config
        commit = git_commit(self.root)
        versions = library_versions()
        seed_everything(config.seed)
        evaluator = self.components.evaluator(config.metrics) if config.metrics else None
        perturbations = {c: self.components.perturbation(c, config.seed) for c in config.perturbations}
        dataset = self.components.datasets.create(config.dataset, max_images=config.max_images)
        detector = self.components.detectors.create(config.network, device=config.device)
        detector.warmup(config.warmup_iterations)
        if config.threads is not None:
            # Dopo il riscaldamento: la prima inferenza di Ultralytics cambia i thread.
            torch.set_num_threads(config.threads)
        described = detector.metadata()
        runtime = described["runtime"]
        if config.measure_cost:
            # I tempi valgono solo con la macchina che li ha misurati.
            runtime += f"; {processor_name()}, {torch.get_num_threads()} thread di PyTorch"
        run = RunMetadata(
            run_id=config.run_id,
            network=described["network"],
            network_version=described["network_version"],
            dataset=dataset.name,
            dataset_version=dataset.version,
            dataset_license=dataset.license,
            input_resolution=described["input_resolution"],
            runtime=runtime,
            image_decoding=IMAGE_DECODING,
            warmup_iterations=described["warmup_iterations"],
            seed=config.seed,
            commit=commit,
            library_versions=versions,
        )
        results: ResultSet | None = None
        for condition in config.conditions:
            results = self.pipeline.run(
                dataset,
                perturbations.get(condition),
                detector,
                evaluator,
                run=run,
                condition=condition,
                seed=config.seed,
                results=results,
                measure_cost=config.measure_cost,
            )
        if config.threads is not None and torch.get_num_threads() != config.threads:
            raise RuntimeError(
                f"{config.run_id}: durante le misure i thread di PyTorch sono passati da "
                f"{config.threads} a {torch.get_num_threads()}"
            )
        if config.measure_cost:
            results.add_metrics(run.run_id, (), [
                MetricResult(name="peak_memory_MB", library="boss", value=peak_memory_mb()),
                MetricResult(name="torch_threads", library="torch", value=torch.get_num_threads()),
            ])
        path = self.results_path
        path.parent.mkdir(parents=True, exist_ok=True)
        results.to_jsonl(path)
        shown = path.relative_to(self.root).as_posix() if path.is_relative_to(self.root) else path.as_posix()
        return RunRecord(
            run_id=config.run_id,
            config_hash=config.hash(),
            seed=config.seed,
            commit=commit,
            library_versions=versions,
            results_path=shown,
            config=config.to_dict(),
            detector=described,
        )


class BatchRunner:
    """Esegue in ordine i comandi ricevuti e registra le tracce (pattern Command, Invoker).

    Args:
        log: Registro in cui finisce ogni :class:`RunRecord`.
    """

    def __init__(self, log: RunLog) -> None:
        self.log = log
        self.queue: list[Command] = []

    def submit(self, command: Command) -> None:
        """Mette in coda un comando.

        Args:
            command: Comando da eseguire con :meth:`run_all`.

        Raises:
            TypeError: Se ``command`` non è un :class:`Command`.
        """
        if not isinstance(command, Command):
            raise TypeError(f"atteso Command, trovato {type(command).__name__}")
        self.queue.append(command)

    def run_all(self) -> list[RunRecord]:
        """Esegue tutti i comandi in coda, in ordine, e svuota la coda.

        Un errore interrompe il batch e si propaga con il suo messaggio (RNF8); le esecuzioni
        già terminate restano nel registro. Un comando con ``isolated`` vero gira in un
        processo nuovo (``spawn``), così tempi e memoria non risentono delle esecuzioni
        precedenti (RNF10).

        Returns:
            Le tracce delle esecuzioni, in ordine.
        """
        records = []
        while self.queue:
            command = self.queue.pop(0)
            if getattr(command, "isolated", False):
                with ProcessPoolExecutor(max_workers=1, mp_context=get_context("spawn")) as pool:
                    record = pool.submit(command.execute).result()
            else:
                record = command.execute()
            self.log.append(record)
            records.append(record)
        return records
