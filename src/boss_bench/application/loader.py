"""ConfigLoader: dal file YAML ai comandi da eseguire (pattern Command, ruolo Client)."""

from __future__ import annotations

from pathlib import Path

from boss_bench.application.commands import Components, RunExperiment
from boss_bench.application.config import ConfigError, read_experiments
from boss_bench.application.pipeline import Pipeline


class ConfigLoader:
    """Legge un file di esperimenti e crea un :class:`RunExperiment` per ogni esperimento.

    Reti e dataset si controllano subito nei registri, così un nome sbagliato emerge prima
    di qualunque inferenza (RNF8).

    Args:
        components: Registri dei componenti.
        root: Radice del repository.
        pipeline: Pipeline condivisa dai comandi; predefinita una nuova :class:`Pipeline`.
    """

    def __init__(self, components: Components, root: str | Path, pipeline: Pipeline | None = None) -> None:
        self.components = components
        self.root = Path(root)
        self.pipeline = pipeline or Pipeline()

    def load(self, path: str | Path) -> list[RunExperiment]:
        """Legge il file e restituisce i comandi, con le reti nel ciclo esterno.

        Args:
            path: File YAML degli esperimenti.

        Returns:
            Un comando per ogni coppia (rete, dataset).

        Raises:
            FileNotFoundError: Se il file non esiste.
            ConfigError: Se il file non è valido o nomina una rete o un dataset non definiti.
        """
        configs = read_experiments(path)
        networks, datasets = self.components.detectors.names(), self.components.datasets.names()
        for config in configs:
            if config.network not in networks:
                raise ConfigError(f"rete {config.network!r} non definita; definite: {networks}", path, "networks")
            if config.dataset not in datasets:
                raise ConfigError(f"dataset {config.dataset!r} non definito; definiti: {datasets}", path, "datasets")
        return [RunExperiment(config, self.pipeline, self.components, self.root) for config in configs]
