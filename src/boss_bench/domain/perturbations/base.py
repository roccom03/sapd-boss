"""Decorator delle perturbazioni: interfaccia, componente pulito e decoratore astratto."""
from __future__ import annotations

from abc import ABC, abstractmethod

import numpy as np


class Perturbation(ABC):
    """Interfaccia comune (Component) di ogni perturbazione."""

    @abstractmethod
    def apply(self, image: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        """Restituisce l'immagine perturbata.

        Args:
            image: Immagine RGB ``uint8`` di forma ``(H, W, 3)``.
            rng: Generatore creato dall'esperimento dal seme della configurazione; è l'unica
                fonte di casualità ammessa (RNF1).

        Returns:
            Nuova immagine ``uint8`` della stessa forma; l'ingresso non viene modificato.
        """


class Identity(Perturbation):
    """Componente concreto: il riferimento pulito, restituisce una copia dell'immagine."""

    def apply(self, image: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        """Restituisce una copia dell'immagine senza modificarla.

        Args:
            image: Immagine RGB ``uint8``.
            rng: Non usato.

        Returns:
            Copia di ``image``.
        """
        _check_image(image)
        return image.copy()


class PerturbationDecorator(Perturbation):
    """Decoratore astratto: applica ``inner`` e poi la propria perturbazione.

    Le sottoclassi ridefiniscono solo :meth:`perturb`.

    Args:
        inner: Perturbazione avvolta, applicata per prima.
        severity: Intensità intera da 1 a 5.

    Raises:
        ValueError: Se ``severity`` non è un intero tra 1 e 5.
    """

    def __init__(self, inner: Perturbation, severity: int) -> None:
        if isinstance(severity, bool) or not isinstance(severity, int) or not 1 <= severity <= 5:
            raise ValueError(f"{type(self).__name__}: severity deve essere un intero da 1 a 5, non {severity!r}")
        self.inner = inner
        self.severity = severity

    def apply(self, image: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        """Applica ``inner`` e poi :meth:`perturb` al risultato.

        Args:
            image: Immagine RGB ``uint8``.
            rng: Generatore di numeri casuali condiviso dalla catena.

        Returns:
            Immagine ``uint8`` con tutte le perturbazioni della catena.
        """
        out = self.perturb(self.inner.apply(image, rng), rng)
        if out.dtype != np.uint8 or out.shape != image.shape:
            raise RuntimeError(
                f"{type(self).__name__}.perturb ha restituito {out.dtype} {out.shape}, atteso uint8 {image.shape}"
            )
        return out

    @abstractmethod
    def perturb(self, image: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        """Applica la sola perturbazione di questa classe.

        Args:
            image: Immagine RGB ``uint8`` già passata da ``inner``.
            rng: Generatore di numeri casuali.

        Returns:
            Immagine ``uint8`` della stessa forma.
        """


def _check_image(image: np.ndarray) -> None:
    if not isinstance(image, np.ndarray) or image.dtype != np.uint8 or image.ndim != 3 or image.shape[2] != 3:
        got = f"{image.dtype} {image.shape}" if isinstance(image, np.ndarray) else type(image).__name__
        raise ValueError(f"attesa un'immagine RGB uint8 (H, W, 3), ricevuto {got}")
