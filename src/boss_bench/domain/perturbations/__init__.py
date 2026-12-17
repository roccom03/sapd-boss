"""Libreria di perturbazioni componibili (pattern Decorator).

Esempio::

    import numpy as np
    from boss_bench.domain.perturbations import REGISTRY

    chain = REGISTRY.build([{"name": "rain", "severity": 3}, {"name": "motion_blur", "severity": 2}])
    out = chain.apply(image, np.random.default_rng(seed))

``REGISTRY`` contiene le sette perturbazioni del banco con i nomi usati nella configurazione:
``rain``, ``fog``, ``darkness``, ``backlight``, ``motion_blur``, ``gaussian_noise``,
``jpeg_compression``.
"""
from boss_bench.domain.perturbations.base import Identity, Perturbation, PerturbationDecorator
from boss_bench.domain.perturbations.corruptions import Fog, GaussianNoise, JpegCompression, MotionBlur
from boss_bench.domain.perturbations.custom import Backlight, Darkness, Rain
from boss_bench.domain.perturbations.registry import PerturbationRegistry

REGISTRY = PerturbationRegistry()
for _name, _cls in {
    "rain": Rain,
    "fog": Fog,
    "darkness": Darkness,
    "backlight": Backlight,
    "motion_blur": MotionBlur,
    "gaussian_noise": GaussianNoise,
    "jpeg_compression": JpegCompression,
}.items():
    REGISTRY.register(_name, _cls)

__all__ = [
    "Perturbation",
    "Identity",
    "PerturbationDecorator",
    "Rain",
    "Fog",
    "Darkness",
    "Backlight",
    "MotionBlur",
    "GaussianNoise",
    "JpegCompression",
    "PerturbationRegistry",
    "REGISTRY",
]
