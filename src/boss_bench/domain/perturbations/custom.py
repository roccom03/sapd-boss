"""Perturbazioni implementate dal gruppo: pioggia, buio e controluce.

imagecorruptions non le copre. Sono modelli semplici, solo in NumPy, pensati per immagini
senza profondità (COCO, HomeObjects-3K): i limiti di ognuno sono scritti nel docstring della
classe e vanno riportati nel report. Tutta la casualità viene da ``rng`` (RNF1).

Le tabelle dei parametri hanno una riga per intensità, dalla 1 alla 5.
"""
from __future__ import annotations

import numpy as np

from boss_bench.domain.perturbations.base import PerturbationDecorator


def _to_float(image: np.ndarray) -> np.ndarray:
    return image.astype(np.float32) / 255.0


def _to_uint8(x: np.ndarray) -> np.ndarray:
    return (np.clip(x, 0.0, 1.0) * 255.0 + 0.5).astype(np.uint8)


class Rain(PerturbationDecorator):
    """Pioggia: scie di gocce chiare e inclinate su una scena più scura.

    Modello: ``n = densità * H * W`` scie rettilinee spesse un pixel, lunghe una frazione
    dell'altezza, tutte con la stessa inclinazione (vento) estratta da ``rng`` in [-15°, 15°].
    Ogni pixel di una scia è schiarito verso il grigio chiaro con peso ``alpha``; l'intera
    immagine è scurita del fattore ``dim`` (cielo coperto).

    Approssimazione (nessuna profondità): le gocce hanno tutte la stessa dimensione e
    densità, indipendentemente dalla distanza; mancano velo atmosferico, gocce sull'obiettivo
    e riflessi sull'asfalto bagnato.
    """

    #: (densità di scie per pixel, lunghezza / H, alpha, dim)
    PARAMS = (
        (0.0005, 0.03, 0.30, 0.95),
        (0.0010, 0.04, 0.35, 0.90),
        (0.0020, 0.05, 0.40, 0.85),
        (0.0030, 0.06, 0.50, 0.80),
        (0.0040, 0.07, 0.60, 0.75),
    )

    def perturb(self, image: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        """Disegna le scie di pioggia.

        Args:
            image: Immagine RGB ``uint8``.
            rng: Generatore per posizioni e inclinazione delle scie.

        Returns:
            Immagine ``uint8`` con pioggia.
        """
        density, rel_len, alpha, dim = self.PARAMS[self.severity - 1]
        h, w = image.shape[:2]
        n = max(1, int(density * h * w))
        length = max(2, int(rel_len * h))
        angle = np.deg2rad(rng.uniform(-15.0, 15.0))
        x0 = rng.uniform(0, w, n)
        y0 = rng.uniform(-length, h, n)  # le scie possono entrare dal bordo superiore
        t = np.linspace(0.0, 1.0, length)
        xs = np.rint(x0[:, None] + t * length * np.sin(angle)).astype(int).ravel()
        ys = np.rint(y0[:, None] + t * length * np.cos(angle)).astype(int).ravel()
        ok = (xs >= 0) & (xs < w) & (ys >= 0) & (ys < h)
        mask = np.zeros((h, w, 1), dtype=np.float32)
        mask[ys[ok], xs[ok]] = 1.0
        x = _to_float(image) * dim
        return _to_uint8(x + alpha * mask * (0.8 - x))


class Darkness(PerturbationDecorator):
    """Buio: sottoesposizione con curva gamma e rumore del sensore.

    Modello: ``y = f * x**gamma + N(0, sigma)`` con ``x`` in [0, 1], rumore gaussiano
    indipendente per pixel e canale estratto da ``rng``.

    Approssimazione: il rumore reale in scarsa luce è di tipo Poisson-Gaussiano e dipende
    dal sensore; mancano luci artificiali, dominanti di colore e sfocatura da tempi di posa
    lunghi.
    """

    #: (fattore di luminosità f, gamma, sigma del rumore)
    PARAMS = (
        (0.60, 1.2, 0.010),
        (0.45, 1.4, 0.015),
        (0.30, 1.6, 0.020),
        (0.20, 1.8, 0.030),
        (0.10, 2.0, 0.040),
    )

    def perturb(self, image: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        """Scurisce l'immagine e aggiunge rumore.

        Args:
            image: Immagine RGB ``uint8``.
            rng: Generatore per il rumore.

        Returns:
            Immagine ``uint8`` scura.
        """
        f, gamma, sigma = self.PARAMS[self.severity - 1]
        x = f * _to_float(image) ** gamma
        return _to_uint8(x + rng.normal(0.0, sigma, image.shape).astype(np.float32))


class Backlight(PerturbationDecorator):
    """Controluce: scena sottoesposta e alone luminoso di una sorgente in alto.

    Modello: ``y = e * x + I * exp(-r**2 / (2 s**2)) * colore``, dove ``r`` è la distanza dal
    centro della sorgente, estratto da ``rng`` nella fascia superiore dell'immagine
    (x in [0,2 W, 0,8 W], y in [0, 0,3 H]), e ``colore`` è un bianco caldo.

    Approssimazione: la silhouette degli oggetti è resa con una sottoesposizione uniforme
    (manca la geometria della scena) e l'abbagliamento è un alone gaussiano 2D, senza
    riflessi interni dell'obiettivo (lens flare) né saturazione del sensore.
    """

    #: (esposizione e, intensità dell'alone I, raggio s / max(H, W))
    PARAMS = (
        (0.80, 0.4, 0.15),
        (0.65, 0.6, 0.20),
        (0.50, 0.8, 0.25),
        (0.40, 1.0, 0.30),
        (0.30, 1.2, 0.35),
    )
    COLOR = np.array([1.0, 0.95, 0.85], dtype=np.float32)

    def perturb(self, image: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        """Sottoespone la scena e aggiunge l'alone.

        Args:
            image: Immagine RGB ``uint8``.
            rng: Generatore per la posizione della sorgente.

        Returns:
            Immagine ``uint8`` in controluce.
        """
        e, intensity, rel_radius = self.PARAMS[self.severity - 1]
        h, w = image.shape[:2]
        cx = rng.uniform(0.2 * w, 0.8 * w)
        cy = rng.uniform(0.0, 0.3 * h)
        s = rel_radius * max(h, w)
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        glow = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2.0 * s * s))
        return _to_uint8(e * _to_float(image) + intensity * glow[..., None] * self.COLOR)
