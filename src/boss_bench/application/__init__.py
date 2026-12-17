"""Livello applicativo: configurazione, comandi, pipeline e comando unico (pattern Command).

* :class:`ConfigLoader` (Client) legge il YAML e crea i :class:`RunExperiment`;
* :class:`BatchRunner` (Invoker) li esegue e registra ogni :class:`RunRecord` nel
  :class:`RunLog`;
* :class:`RunExperiment` (ConcreteCommand) crea i componenti dai registri e usa la
  :class:`Pipeline` (Receiver);
* :func:`~boss_bench.application.cli.main` è il comando ``boss-bench`` (RNF7).
"""

from boss_bench.application.commands import (
    BatchRunner,
    Command,
    ComponentNotAvailableError,
    Components,
    RunExperiment,
    RunLog,
    RunRecord,
)
from boss_bench.application.config import ConfigError, ExperimentConfig, parse_conditions, read_experiments
from boss_bench.application.environment import config_hash, git_commit, library_versions, seed_everything
from boss_bench.application.loader import ConfigLoader
from boss_bench.application.pipeline import Pipeline, image_rng
from boss_bench.application.registries import (
    DatasetRegistry,
    DetectorRegistry,
    PluginRegistry,
    UnknownComponentError,
)

__all__ = [
    "BatchRunner",
    "Command",
    "ComponentNotAvailableError",
    "Components",
    "ConfigError",
    "ConfigLoader",
    "DatasetRegistry",
    "DetectorRegistry",
    "ExperimentConfig",
    "Pipeline",
    "PluginRegistry",
    "RunExperiment",
    "RunLog",
    "RunRecord",
    "UnknownComponentError",
    "config_hash",
    "git_commit",
    "image_rng",
    "library_versions",
    "parse_conditions",
    "read_experiments",
    "seed_everything",
]
