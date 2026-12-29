"""Configurazione degli esperimenti: il file YAML e :class:`ExperimentConfig` (RNF1, RNF6).

Un file YAML descrive un gruppo di esperimenti, uno per ogni coppia di rete e dataset::

    seed: 0
    networks: [yolov8n, faster_rcnn]
    datasets: [coco_val2017]
    metrics: [map50, ece]            # facoltativo; vuoto = solo rilevamenti
    perturbations:                   # facoltativo; il riferimento pulito c'è sempre
      - {name: fog, severities: [1, 2, 3, 4, 5]}
      - compose: [{name: rain, severity: 3}, {name: motion_blur, severity: 2}]
    max_images: 50                   # facoltativo; stesso sottoinsieme per tutte le reti
    warmup_iterations: 3             # facoltativo, predefinito 0
    device: cpu                      # facoltativo, predefinito cpu
    measure_cost: false              # facoltativo: tempi per stadio e memoria (RNF10)
    threads: 4                       # facoltativo: thread di PyTorch sulla CPU
    output_dir: results/esempio      # facoltativo, predefinito results

Ogni voce di ``perturbations`` dà una o più condizioni: ``{name, severities}`` una
condizione per intensità, ``{compose: [...]}`` una condizione con più perturbazioni
composte nell'ordine dato (pattern Decorator).
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

from boss_bench.application.environment import config_hash
from boss_bench.schema import condition_label, normalize_perturbations

Condition = tuple[tuple[str, int], ...]

_REQUIRED = {"seed", "networks", "datasets"}
_OPTIONAL = {"metrics", "perturbations", "max_images", "warmup_iterations", "device", "measure_cost", "threads", "output_dir"}


class ConfigError(ValueError):
    """Configurazione non valida: il messaggio indica file e chiave (RNF8)."""

    def __init__(self, message: str, path: str | Path | None = None, key: str | None = None) -> None:
        where = ", ".join(part for part in (str(path) if path else None, f"chiave {key}" if key else None) if part)
        super().__init__(f"{where}: {message}" if where else message)


def _names(value: Any, key: str, path: Path | None, *, allow_empty: bool = False) -> tuple[str, ...]:
    if not isinstance(value, list) or (not value and not allow_empty):
        raise ConfigError("attesa una lista" + ("" if allow_empty else " non vuota") + " di nomi", path, key)
    for item in value:
        if not isinstance(item, str) or not item.strip():
            raise ConfigError(f"nome non valido: {item!r}", path, key)
    if len(set(value)) != len(value):
        raise ConfigError(f"nomi ripetuti: {value}", path, key)
    return tuple(value)


def _non_negative_int(value: Any, key: str, path: Path | None, *, positive: bool = False) -> int:
    if not isinstance(value, int) or isinstance(value, bool) or value < (1 if positive else 0):
        raise ConfigError(f"atteso un intero {'positivo' if positive else '>= 0'}, trovato {value!r}", path, key)
    return value


def parse_conditions(items: Any, path: Path | None = None) -> tuple[Condition, ...]:
    """Espande la voce ``perturbations`` del YAML nelle condizioni da valutare.

    Args:
        items: Lista di ``{name, severities}`` o ``{compose: [{name, severity}, ...]}``.
        path: File di provenienza, per i messaggi d'errore.

    Returns:
        Le condizioni nell'ordine del file, senza il riferimento pulito.

    Raises:
        ConfigError: Se una voce non è valida o una condizione è ripetuta.
    """
    if not isinstance(items, list):
        raise ConfigError("attesa una lista", path, "perturbations")
    conditions: list[Condition] = []
    for i, item in enumerate(items):
        key = f"perturbations[{i}]"
        if isinstance(item, dict) and set(item) == {"name", "severities"}:
            severities = item["severities"]
            if not isinstance(severities, list) or not severities:
                raise ConfigError("severities deve essere una lista non vuota", path, key)
            specs = [[(item["name"], severity)] for severity in severities]
        elif isinstance(item, dict) and set(item) == {"compose"}:
            if not isinstance(item["compose"], list) or len(item["compose"]) < 2:
                raise ConfigError("compose deve elencare almeno due perturbazioni", path, key)
            specs = [item["compose"]]
        else:
            raise ConfigError("attesa {name, severities} oppure {compose: [...]}", path, key)
        for spec in specs:
            try:
                condition = normalize_perturbations(spec)
            except ValueError as error:
                raise ConfigError(str(error), path, key) from error
            if condition in conditions:
                raise ConfigError(f"condizione ripetuta: {condition_label(condition)}", path, key)
            conditions.append(condition)
    return tuple(conditions)


@dataclass(frozen=True)
class ExperimentConfig:
    """Un esperimento: una rete su un dataset, con le condizioni e le metriche.

    Attributes:
        network: Nome della rete nelle definizioni (``configs/weights.yaml``).
        dataset: Nome del dataset nelle definizioni (``configs/datasets.yaml``).
        perturbations: Condizioni perturbate da valutare oltre al riferimento pulito.
        seed: Seme dell'esperimento (RNF1).
        metrics: Nomi delle metriche; vuoto per registrare solo i rilevamenti.
        output_dir: Cartella dei risultati.
        max_images: Se dato, solo le prime immagini del dataset.
        warmup_iterations: Inferenze di riscaldamento prima delle misure (RNF3).
        device: Dispositivo PyTorch.
        measure_cost: Se vero, misura il tempo di ogni stadio della rete e la memoria di
            picco, in un processo isolato (RNF10).
        threads: Se dato, numero di thread di PyTorch sulla CPU durante le misure. Senza,
            decidono le librerie: Ultralytics, per esempio, porta PyTorch a
            ``min(8, CPU - 1)`` thread quando sceglie il dispositivo.
    """

    network: str
    dataset: str
    perturbations: tuple[Condition, ...]
    seed: int
    metrics: tuple[str, ...] = ()
    output_dir: str = "results"
    max_images: int | None = None
    warmup_iterations: int = 0
    device: str = "cpu"
    measure_cost: bool = False
    threads: int | None = None

    @property
    def run_id(self) -> str:
        """Identificativo dell'esecuzione: ``<rete>__<dataset>``."""
        return f"{self.network}__{self.dataset}"

    @property
    def conditions(self) -> tuple[Condition, ...]:
        """Tutte le condizioni, con il riferimento pulito per primo."""
        return ((), *self.perturbations)

    def to_dict(self) -> dict[str, Any]:
        """Restituisce la configurazione come dizionario serializzabile in JSON.

        ``measure_cost`` e ``threads`` compaiono solo se usati, così le configurazioni scritte
        prima di RNF10 conservano lo stesso dizionario e lo stesso hash.
        """
        data = {
            "network": self.network,
            "dataset": self.dataset,
            "perturbations": [[{"name": n, "severity": s} for n, s in c] for c in self.perturbations],
            "seed": self.seed,
            "metrics": list(self.metrics),
            "output_dir": self.output_dir,
            "max_images": self.max_images,
            "warmup_iterations": self.warmup_iterations,
            "device": self.device,
        }
        if self.measure_cost:
            data["measure_cost"] = True
        if self.threads is not None:
            data["threads"] = self.threads
        return data

    def hash(self) -> str:
        """SHA-256 della configurazione in forma canonica (RNF1, RNF6).

        ``output_dir`` non entra nell'hash: dice dove scrivere, non che cosa si misura, quindi
        lo stesso esperimento scritto in due cartelle ha lo stesso hash.
        """
        identity = self.to_dict()
        del identity["output_dir"]
        return config_hash(identity)


def parse_experiments(data: Any, path: Path | None = None) -> list[ExperimentConfig]:
    """Controlla il contenuto di un file di esperimenti e lo espande.

    Args:
        data: Contenuto del YAML già letto.
        path: File di provenienza, per i messaggi d'errore.

    Returns:
        Un :class:`ExperimentConfig` per ogni coppia (rete, dataset), con le reti nel ciclo
        esterno, nell'ordine del file.

    Raises:
        ConfigError: Se manca una chiave obbligatoria, c'è una chiave sconosciuta o un valore
            non è valido.
    """
    if not isinstance(data, dict):
        raise ConfigError("atteso un dizionario", path)
    missing = sorted(_REQUIRED - set(data))
    if missing:
        raise ConfigError(f"mancano le chiavi {missing}", path)
    unknown = sorted(set(data) - _REQUIRED - _OPTIONAL)
    if unknown:
        raise ConfigError(f"chiavi sconosciute {unknown}; ammesse {sorted(_REQUIRED | _OPTIONAL)}", path)
    seed = _non_negative_int(data["seed"], "seed", path)
    networks = _names(data["networks"], "networks", path)
    datasets = _names(data["datasets"], "datasets", path)
    metrics = _names(data.get("metrics", []), "metrics", path, allow_empty=True)
    conditions = parse_conditions(data.get("perturbations", []), path)
    max_images = data.get("max_images")
    if max_images is not None:
        max_images = _non_negative_int(max_images, "max_images", path, positive=True)
    warmup = _non_negative_int(data.get("warmup_iterations", 0), "warmup_iterations", path)
    device = data.get("device", "cpu")
    measure_cost = data.get("measure_cost", False)
    if not isinstance(measure_cost, bool):
        raise ConfigError(f"atteso true o false, trovato {measure_cost!r}", path, "measure_cost")
    threads = data.get("threads")
    if threads is not None:
        threads = _non_negative_int(threads, "threads", path, positive=True)
    output_dir = data.get("output_dir", "results")
    for key, value in (("device", device), ("output_dir", output_dir)):
        if not isinstance(value, str) or not value.strip():
            raise ConfigError(f"atteso un testo non vuoto, trovato {value!r}", path, key)
    return [
        ExperimentConfig(
            network=network, dataset=dataset, perturbations=conditions, seed=seed, metrics=metrics,
            output_dir=output_dir, max_images=max_images, warmup_iterations=warmup, device=device,
            measure_cost=measure_cost, threads=threads,
        )
        for network in networks
        for dataset in datasets
    ]


def read_experiments(path: str | Path) -> list[ExperimentConfig]:
    """Legge e controlla un file YAML di esperimenti.

    Args:
        path: File YAML.

    Returns:
        Gli esperimenti, come :func:`parse_experiments`.

    Raises:
        FileNotFoundError: Se il file non esiste.
        ConfigError: Se il YAML non è leggibile o non è valido.
    """
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"file di esperimenti non trovato: {path}")
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        raise ConfigError(f"YAML non valido: {error}", path) from error
    return parse_experiments(data, path)
