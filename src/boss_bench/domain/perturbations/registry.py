"""Registro a plug-in delle perturbazioni."""
from __future__ import annotations

from collections.abc import Iterable, Mapping

from boss_bench.domain.perturbations.base import Identity, Perturbation, PerturbationDecorator


class PerturbationRegistry:
    """Associa un nome a ogni classe di perturbazione e costruisce le catene.

    Una nuova perturbazione entra con :meth:`register`, senza modificare il codice esistente
    (RNF4).
    """

    def __init__(self) -> None:
        self._classes: dict[str, type[PerturbationDecorator]] = {}

    def register(self, name: str, cls: type) -> None:
        """Registra una classe di perturbazione.

        Args:
            name: Nome usato nella configurazione, per esempio ``"rain"``.
            cls: Sottoclasse di :class:`PerturbationDecorator`.

        Raises:
            TypeError: Se ``cls`` non è una sottoclasse di :class:`PerturbationDecorator`.
            ValueError: Se ``name`` è già registrato.
        """
        if not (isinstance(cls, type) and issubclass(cls, PerturbationDecorator)):
            raise TypeError(f"{cls!r} non è una sottoclasse di PerturbationDecorator")
        if name in self._classes:
            raise ValueError(f"perturbazione '{name}' già registrata ({self._classes[name].__name__})")
        self._classes[name] = cls

    def names(self) -> list[str]:
        """Restituisce i nomi registrati, in ordine alfabetico."""
        return sorted(self._classes)

    def build(self, specs: Iterable[Mapping], seed: int | None = None) -> Perturbation:
        """Costruisce la catena di perturbazioni a partire da ``Identity``.

        La prima voce di ``specs`` è la più interna, cioè la prima applicata:
        ``[rain(3), motion_blur(2)]`` diventa ``MotionBlur(Rain(Identity(), 3), 2)``.

        Args:
            specs: Voci ``{"name": str, "severity": int}``, come nel file YAML. Una lista vuota
                restituisce ``Identity()`` (riferimento pulito).
            seed: Non usato: la casualità arriva dal ``rng`` passato ad ``apply``. Resta per
                allineamento al diagramma ``decorator_seq``.

        Returns:
            La perturbazione più esterna della catena.

        Raises:
            KeyError: Se un nome non è registrato.
            ValueError: Se una voce non ha ``name`` e ``severity`` o l'intensità non è valida.
        """
        chain: Perturbation = Identity()
        for spec in specs:
            if not isinstance(spec, Mapping) or set(spec) != {"name", "severity"}:
                raise ValueError(f"voce di perturbazione non valida: {spec!r}; attese le chiavi 'name' e 'severity'")
            name = spec["name"]
            if name not in self._classes:
                raise KeyError(f"perturbazione '{name}' non registrata; disponibili: {', '.join(self.names())}")
            chain = self._classes[name](chain, spec["severity"])
        return chain
