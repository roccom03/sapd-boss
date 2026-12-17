"""Perturbazioni calcolate con la libreria imagecorruptions (Michaelis et al., 2019)."""
from __future__ import annotations

import numpy as np

# ponytail: imagecorruptions 1.1.2 (ultima versione) usa np.float_ in fog(), rimosso in NumPy 2.
# Alias equivalente; togliere se requirements.txt fissa numpy<2.
if not hasattr(np, "float_"):
    np.float_ = np.float64

from imagecorruptions import corrupt  # noqa: E402

from boss_bench.domain.perturbations.base import PerturbationDecorator


class _ImageCorruption(PerturbationDecorator):
    """Base comune delle perturbazioni di imagecorruptions.

    imagecorruptions usa il generatore globale di NumPy. Prima di ogni chiamata lo si
    inizializza con un valore estratto da ``rng``, così il risultato dipende solo dal seme
    dell'esperimento (RNF1); lo stato globale precedente viene poi ripristinato.
    """

    corruption_name: str = ""

    def perturb(self, image: np.ndarray, rng: np.random.Generator) -> np.ndarray:
        """Chiama ``imagecorruptions.corrupt`` con il nome e l'intensità della classe.

        Args:
            image: Immagine RGB ``uint8``.
            rng: Generatore da cui si estrae il seme per NumPy globale.

        Returns:
            Immagine ``uint8`` perturbata.
        """
        seed = int(rng.integers(0, 2**32))
        saved = np.random.get_state()
        try:
            np.random.seed(seed)
            out = corrupt(image, corruption_name=self.corruption_name, severity=self.severity)
        finally:
            np.random.set_state(saved)
        return np.clip(np.asarray(out), 0, 255).astype(np.uint8)


class Fog(_ImageCorruption):
    """Nebbia (``fog`` di imagecorruptions).

    Approssimazione: COCO e HomeObjects-3K non hanno la profondità, quindi la nebbia è un
    frattale (plasma) uniforme sull'immagine e non cresce con la distanza come nel modello
    fisico usato per Foggy Cityscapes.
    """

    corruption_name = "fog"


class MotionBlur(_ImageCorruption):
    """Sfocatura da movimento (``motion_blur`` di imagecorruptions)."""

    corruption_name = "motion_blur"


class GaussianNoise(_ImageCorruption):
    """Rumore gaussiano del sensore (``gaussian_noise`` di imagecorruptions)."""

    corruption_name = "gaussian_noise"


class JpegCompression(_ImageCorruption):
    """Compressione JPEG (``jpeg_compression`` di imagecorruptions); deterministica."""

    corruption_name = "jpeg_compression"
