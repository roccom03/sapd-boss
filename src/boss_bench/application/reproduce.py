"""Riproduzione completa con un solo comando (RNF7): ``boss-bench reproduce``.

Il piano di riproduzione (``configs/riproduzione.yaml``) elenca i file di esperimenti che
producono i numeri del report. :func:`reproduce` esegue, nell'ordine:

1. scarica i pesi mancanti e verifica l'hash di tutti (:func:`fetch_weights`);
2. legge gli esperimenti e controlla che reti e dataset siano definiti;
3. apre ogni dataset usato e ne legge la prima immagine (:func:`check_datasets`), così un
   dato mancante emerge prima di ore di inferenza;
4. crea una volta le metriche e le perturbazioni chieste (:func:`check_components`);
5. esegue gli esperimenti e li registra in ``<results_dir>/run_log.jsonl``;
6. genera il report con il generatore del livello di uscita.

Un errore in qualunque passo interrompe la riproduzione con il suo messaggio (RNF8).
"""

from __future__ import annotations

import urllib.request
from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Protocol

import yaml

from boss_bench.application.commands import (
    BatchRunner,
    ComponentNotAvailableError,
    Components,
    RunExperiment,
    RunLog,
    RunRecord,
)
from boss_bench.application.config import ConfigError, ExperimentConfig
from boss_bench.application.loader import ConfigLoader
from boss_bench.domain.detectors import check_weights

#: Piano di riproduzione predefinito, relativo alla radice del repository.
DEFAULT_PLAN = Path("configs/riproduzione.yaml")

#: Nome del registro delle esecuzioni nella cartella dei risultati.
RUN_LOG_NAME = "run_log.jsonl"

#: Secondi di attesa massima di :func:`download` per la connessione e per ogni lettura.
DOWNLOAD_TIMEOUT = 60.0

_PLAN_KEYS = {"experiments", "results_dir", "report_dir"}


class ReportGenerator(Protocol):
    """Contratto del livello di uscita per la riproduzione.

    Il generatore riceve le esecuzioni appena registrate e scrive il report di robustezza.
    """

    def generate(self, records: Sequence[RunRecord], results_dir: Path, report_dir: Path) -> list[Path]:
        """Scrive il report e restituisce i file prodotti.

        Args:
            records: Le esecuzioni, nell'ordine in cui sono state eseguite.
            results_dir: Cartella dei risultati (``results/``).
            report_dir: Cartella in cui scrivere il report.
        """


@dataclass(frozen=True)
class ReproductionPlan:
    """Che cosa riprodurre e dove scrivere.

    Attributes:
        experiments: File di esperimenti, nell'ordine di esecuzione.
        results_dir: Cartella dei risultati: ogni ``output_dir`` degli esperimenti deve
            stare dentro di essa (RNF6).
        report_dir: Cartella del report.
    """

    experiments: tuple[Path, ...]
    results_dir: Path
    report_dir: Path


@dataclass(frozen=True)
class ReproductionResult:
    """Esito di :func:`reproduce`.

    Attributes:
        records: Le esecuzioni registrate.
        log_path: Registro delle esecuzioni.
        report_paths: File del report; vuoto se il report non è stato chiesto.
    """

    records: tuple[RunRecord, ...]
    log_path: Path
    report_paths: tuple[Path, ...]


def _inside(path: Path, root: Path) -> Path:
    return path if path.is_absolute() else root / path


def read_plan(path: str | Path, root: str | Path) -> ReproductionPlan:
    """Legge e controlla il piano di riproduzione.

    Args:
        path: File YAML del piano, con ``experiments`` (lista di file), ``results_dir`` e
            ``report_dir``; i percorsi relativi sono relativi a ``root``.
        root: Radice del repository.

    Returns:
        Il piano, con percorsi assoluti.

    Raises:
        FileNotFoundError: Se il piano o uno dei file di esperimenti non esiste.
        ConfigError: Se il piano non è valido.
    """
    root = Path(root)
    path = _inside(Path(path), root)
    if not path.is_file():
        raise FileNotFoundError(f"piano di riproduzione non trovato: {path}")
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except yaml.YAMLError as error:
        raise ConfigError(f"YAML non leggibile: {error}", path) from error
    if not isinstance(data, dict):
        raise ConfigError("atteso un dizionario", path)
    if set(data) != _PLAN_KEYS:
        raise ConfigError(f"chiavi attese {sorted(_PLAN_KEYS)}, trovate {sorted(data)}", path)
    experiments = data["experiments"]
    if not isinstance(experiments, list) or not experiments:
        raise ConfigError("attesa una lista non vuota di file", path, "experiments")
    files = []
    for item in experiments:
        if not isinstance(item, str) or not item.strip():
            raise ConfigError(f"atteso un percorso, trovato {item!r}", path, "experiments")
        file = _inside(Path(item), root)
        if not file.is_file():
            raise FileNotFoundError(f"file di esperimenti del piano non trovato: {file}")
        if file in files:
            raise ConfigError(f"file ripetuto: {item}", path, "experiments")
        files.append(file)
    dirs = []
    for key in ("results_dir", "report_dir"):
        value = data[key]
        if not isinstance(value, str) or not value.strip():
            raise ConfigError(f"atteso un percorso, trovato {value!r}", path, key)
        dirs.append(_inside(Path(value), root))
    return ReproductionPlan(experiments=tuple(files), results_dir=dirs[0], report_dir=dirs[1])


def download(url: str, destination: Path, timeout: float = DOWNLOAD_TIMEOUT) -> None:
    """Scarica un file in un nome temporaneo e lo rinomina solo a download finito.

    Args:
        url: Indirizzo del file.
        destination: Percorso finale.
        timeout: Secondi di attesa massima per la connessione e per ogni lettura: una rete
            ferma interrompe il download con un errore invece di bloccare il comando.
    """
    partial = destination.with_suffix(destination.suffix + ".parziale")
    with urllib.request.urlopen(url, timeout=timeout) as response, open(partial, "wb") as out:
        while block := response.read(1 << 20):
            out.write(block)
    partial.replace(destination)


def fetch_weights(
    weights_list: str | Path,
    weights_dir: str | Path,
    *,
    fetch: Callable[[str, Path], None] = download,
    report: Callable[[str], None] = print,
) -> list[Path]:
    """Scarica i pesi mancanti e verifica l'hash di tutti (RNF1).

    I file già presenti non si riscaricano, ma il loro hash si controlla comunque.

    Args:
        weights_list: ``configs/weights.yaml``, con ``file``, ``url`` e ``sha256`` per rete.
        weights_dir: Cartella dei pesi (``weights/``).
        fetch: Funzione che scarica ``url`` in un percorso.
        report: Dove scrivere l'avanzamento.

    Returns:
        I file verificati, nell'ordine dell'elenco.

    Raises:
        WeightsError: Se un hash non coincide.
        ConfigError: Se l'elenco non è valido.
    """
    weights_list, weights_dir = Path(weights_list), Path(weights_dir)
    entries = yaml.safe_load(weights_list.read_text(encoding="utf-8"))
    if not isinstance(entries, dict) or not entries:
        raise ConfigError("atteso un dizionario non vuoto di reti", weights_list)
    weights_dir.mkdir(parents=True, exist_ok=True)
    verified = []
    for name, entry in entries.items():
        missing = [k for k in ("file", "url", "sha256") if not isinstance(entry, dict) or k not in entry]
        if missing:
            raise ConfigError(f"rete {name!r}: mancano {missing}", weights_list)
        path = weights_dir / entry["file"]
        if not path.is_file():
            report(f"{name}: scarico {entry['url']}")
            fetch(entry["url"], path)
        verified.append(check_weights(path, entry["sha256"]))
        report(f"{name}: {path.name} verificato")
    return verified


def check_datasets(components: Components, names: Iterable[str], *, report: Callable[[str], None] = print) -> None:
    """Apre ogni dataset e ne legge la prima immagine.

    Args:
        components: Registri dei componenti.
        names: Nomi dei dataset da controllare.
        report: Dove scrivere l'avanzamento.

    Raises:
        UnknownComponentError: Se un dataset non è definito.
        FileNotFoundError: Se mancano i file di un dataset.
        ValueError: Se un dataset non ha immagini.
    """
    for name in names:
        dataset = components.datasets.create(name, max_images=1)
        if next(iter(dataset.samples()), None) is None:
            raise ValueError(f"il dataset {name!r} non ha immagini")
        report(f"{name}: dati presenti")


def check_components(
    components: Components, configs: Iterable[ExperimentConfig], *, report: Callable[[str], None] = print
) -> None:
    """Crea una volta le metriche e le catene di perturbazioni chieste dagli esperimenti.

    Un nome sbagliato o un'intensità fuori scala nel YAML fermano così la riproduzione
    prima di caricare reti e immagini, invece che a metà del batch (RNF8).

    Args:
        components: Registri dei componenti.
        configs: Configurazioni degli esperimenti.
        report: Dove scrivere l'avanzamento.

    Raises:
        ComponentNotAvailableError: Se un esperimento chiede perturbazioni o metriche e il
            loro registro non è collegato.
        KeyError: Se una perturbazione o una metrica non è registrata.
        ValueError: Se un'intensità non è valida.
        TypeError: Se una metrica chiede parametri che il YAML non può dare
            (per esempio ``relative_drop``).
    """
    metric_sets: dict[tuple[str, ...], None] = {}
    conditions: dict[Any, None] = {}
    for config in configs:
        if config.metrics:
            metric_sets[tuple(config.metrics)] = None
        conditions.update(dict.fromkeys(config.perturbations))
    for names in metric_sets:
        components.evaluator(names)
    for condition in conditions:
        components.perturbation(condition, 0)
    report(f"{len(metric_sets)} insiemi di metriche e {len(conditions)} condizioni perturbate verificati")


def _trial_dir(output_dir: str, root: Path, results_dir: Path, max_images: int | None) -> str:
    """Controlla che ``output_dir`` stia in ``results_dir`` e, in prova, la sposta in ``prova-<n>``."""
    absolute = _inside(Path(output_dir), root).resolve()
    try:
        relative = absolute.relative_to(results_dir.resolve())
    except ValueError as error:
        raise ConfigError(
            f"output_dir {output_dir!r} è fuori dalla cartella dei risultati {results_dir} (RNF6)"
        ) from error
    if max_images is None:
        return output_dir
    return (results_dir / f"prova-{max_images}" / relative).as_posix()


def reproduce(
    plan_path: str | Path,
    root: str | Path,
    *,
    components: Components | None = None,
    report_generator: ReportGenerator | None = None,
    skip_report: bool = False,
    max_images: int | None = None,
    device: str | None = None,
    fetch: Callable[[str, Path], None] = download,
    report: Callable[[str], None] = print,
) -> ReproductionResult:
    """Riproduce tutti gli esperimenti del piano e genera il report.

    Args:
        plan_path: Piano di riproduzione.
        root: Radice del repository.
        components: Registri; predefiniti quelli di :meth:`Components.from_directory`.
        report_generator: Generatore del report (livello di uscita).
        skip_report: Se vero, si ferma dopo gli esperimenti senza generare il report.
        max_images: Prova ridotta: solo le prime immagini di ogni dataset, con risultati e
            registro in ``<results_dir>/prova-<n>/``, separati da quelli veri.
        device: Se dato, sostituisce il dispositivo di tutti gli esperimenti.
        fetch: Funzione che scarica i pesi mancanti.
        report: Dove scrivere l'avanzamento.

    Returns:
        Le esecuzioni registrate, il registro e i file del report.

    Raises:
        ComponentNotAvailableError: Se il report è chiesto ma il generatore non è collegato;
            il controllo avviene prima di qualunque esecuzione.
        ConfigError: Se il piano o un esperimento non sono validi.
        KeyError: Se un esperimento chiede una perturbazione o una metrica non registrata.
    """
    root = Path(root).resolve()
    plan = read_plan(plan_path, root)
    if not skip_report and report_generator is None:
        raise ComponentNotAvailableError(
            "il generatore del report (livello di uscita) non è collegato: "
            "usare --skip-report per eseguire solo gli esperimenti"
        )
    if max_images is not None and max_images < 1:
        raise ValueError(f"max_images deve essere positivo, trovato {max_images}")

    report("Pesi delle reti")
    fetch_weights(root / "configs" / "weights.yaml", root / "weights", fetch=fetch, report=report)

    components = components or Components.from_directory(root)
    loader = ConfigLoader(components, root)
    commands: list[RunExperiment] = []
    for file in plan.experiments:
        for command in loader.load(file):
            changes: dict[str, Any] = {
                "output_dir": _trial_dir(command.config.output_dir, root, plan.results_dir, max_images)
            }
            if max_images is not None:
                changes["max_images"] = max_images
            if device is not None:
                changes["device"] = device
            commands.append(RunExperiment(replace(command.config, **changes), loader.pipeline, components, root))
    targets = [c.results_path.resolve() for c in commands]
    repeated = sorted({t.relative_to(root).as_posix() if t.is_relative_to(root) else t.as_posix()
                       for t in targets if targets.count(t) > 1})
    if repeated:
        raise ConfigError(f"esperimenti ripetuti nel piano, si sovrascriverebbero: {repeated}")

    report("Dati")
    check_datasets(components, dict.fromkeys(c.config.dataset for c in commands), report=report)

    report("Perturbazioni e metriche")
    check_components(components, (c.config for c in commands), report=report)

    results_dir = plan.results_dir if max_images is None else plan.results_dir / f"prova-{max_images}"
    log_path = results_dir / RUN_LOG_NAME
    report(f"Esperimenti: {len(commands)}")
    runner = BatchRunner(RunLog(log_path))
    for command in commands:
        runner.submit(command)
    records = tuple(runner.run_all())

    paths: tuple[Path, ...] = ()
    if skip_report:
        report("Report non generato (--skip-report)")
    else:
        report_dir = plan.report_dir if max_images is None else results_dir / "report"
        paths = tuple(report_generator.generate(records, results_dir, report_dir))
    return ReproductionResult(records=records, log_path=log_path, report_paths=paths)
