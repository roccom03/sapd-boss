"""Registro a plug-in delle metriche."""
from __future__ import annotations

from typing import Any

from boss_bench.domain.metrics.base import Metric


class MetricRegistry:
    """Associa un nome di configurazione a ogni classe di metrica (RNF4)."""

    def __init__(self) -> None:
        self._classes: dict[str, type[Metric]] = {}

    def register(self, name: str, cls: type) -> None:
        """Registra una classe di metrica.

        Args:
            name: Nome usato nella configurazione, per esempio ``"map50"``.
            cls: Sottoclasse di :class:`Metric`.

        Raises:
            TypeError: Se ``cls`` non è una sottoclasse di :class:`Metric`.
            ValueError: Se ``name`` è già registrato.
        """
        if not (isinstance(cls, type) and issubclass(cls, Metric)):
            raise TypeError(f"{cls!r} non è una sottoclasse di Metric")
        if name in self._classes:
            raise ValueError(f"metrica '{name}' già registrata ({self._classes[name].__name__})")
        self._classes[name] = cls

    def names(self) -> list[str]:
        """Restituisce i nomi registrati, in ordine alfabetico."""
        return sorted(self._classes)

    def create(self, name: str, **params: Any) -> Metric:
        """Crea una metrica dal nome.

        Args:
            name: Nome registrato.
            **params: Parametri del costruttore, per esempio ``size="small"``.

        Returns:
            La metrica.

        Raises:
            KeyError: Se il nome non è registrato.
        """
        if name not in self._classes:
            raise KeyError(f"metrica '{name}' non registrata; disponibili: {', '.join(self.names())}")
        return self._classes[name](**params)
