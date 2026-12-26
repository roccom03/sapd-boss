"""Interfaccia comune dei dataset (pattern Adapter, ruolo Target)."""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterator
from pathlib import Path

import numpy as np
from PIL import Image

from boss_bench.data.class_map import ClassMap
from boss_bench.schema import GROUND_TRUTH_SCORE, Detection, Sample

#: Come il banco decodifica le immagini (campo ``image_decoding`` dei metadati, RNF3).
IMAGE_DECODING = "PIL RGB uint8, senza rotazione EXIF"


def load_image(path: str | Path) -> np.ndarray:
    """Legge un'immagine come array ``uint8`` ``(H, W, 3)`` RGB.

    L'orientamento EXIF non si applica: le annotazioni dei dataset si riferiscono ai pixel
    come sono memorizzati nel file.

    Args:
        path: File dell'immagine.

    Returns:
        L'immagine in RGB.

    Raises:
        FileNotFoundError: Se il file non esiste.
        PIL.UnidentifiedImageError: Se il file non è un'immagine leggibile.
    """
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"immagine non trovata: {path}")
    with Image.open(path) as image:
        return np.array(image.convert("RGB"), dtype=np.uint8)


class DatasetAdapter(ABC):
    """Dataset visto dal banco: un nome, una versione, una licenza e i campioni.

    Ogni adattatore legge il formato del proprio dataset, converte i riquadri in
    ``[x1, y1, x2, y2]`` in pixel e le etichette nello spazio comune con la
    :class:`~boss_bench.data.ClassMap`. I riquadri di classi escluse (``null`` nella tabella)
    si scartano; una classe assente dalla tabella interrompe la lettura (RNF8).

    Args:
        name: Nome del dataset nei risultati, per esempio ``coco``.
        version: Versione o sottoinsieme, per esempio ``val2017``.
        license: Licenza del dataset (RNF6, RNF9).
        class_map: Tabella delle classi.
        class_source: Sorgente delle etichette nella tabella; predefinito ``name``.

    Raises:
        ValueError: Se un testo è vuoto.
        UnmappedClassError: Se ``class_source`` non ha una tabella.
    """

    def __init__(
        self,
        *,
        name: str,
        version: str,
        license: str,
        class_map: ClassMap,
        class_source: str | None = None,
    ) -> None:
        for field, value in (("name", name), ("version", version), ("license", license)):
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field} deve essere un testo non vuoto, trovato {value!r}")
        self.name = name
        self.version = version
        self.license = license
        self.class_map = class_map
        self.class_source = class_source or name
        class_map.labels(self.class_source)  # errore esplicito subito se la sorgente manca

    @property
    def annotated_classes(self) -> frozenset[str]:
        """Etichette comuni che il dataset annota, cioè quelle non escluse nella sua tabella.

        La valutazione confronta le predizioni solo con queste classi: una rete addestrata su
        COCO che trova una persona in HomeObjects-3K, che non annota persone, non commette
        un errore (protocollo di valutazione).
        """
        source = self.class_source
        common = (self.class_map.to_common(source, label) for label in self.class_map.labels(source))
        return frozenset(label for label in common if label is not None)

    def crowd_regions(self) -> dict[str, list[Detection]]:
        """Regioni "folla" del dataset: gruppi di oggetti annotati insieme, senza istanze separate.

        Nella valutazione COCO un rilevamento che non trova un oggetto e cade in una di queste
        regioni (intersezione su area del rilevamento almeno 0,50) è ignorato invece di contare
        come falso positivo. Il banco non le usa nelle metriche (formato ``boss.perception/0.1``
        senza un campo per segnalarle): servono a misurare l'effetto di questa scelta
        (``scripts/regioni_folla.py``). Gli adattatori dei dataset che le annotano ridefiniscono
        il metodo; qui non ce ne sono.

        Returns:
            Da ``image_id`` alle regioni dell'immagine, con etichetta comune; le immagini senza
            regioni possono mancare.
        """
        return {}

    @abstractmethod
    def samples(self) -> Iterator[Sample]:
        """Restituisce i campioni del dataset, sempre nello stesso ordine.

        Yields:
            Un :class:`~boss_bench.schema.Sample` per immagine.
        """

    def ground_truth(
        self, boxes: list[tuple[tuple[float, float, float, float], str]]
    ) -> list[Detection]:
        """Converte riquadri con etichette del dataset in verità di riferimento comune.

        Args:
            boxes: Coppie ``(box, etichetta del dataset)`` con ``box`` in ``[x1, y1, x2, y2]``.

        Returns:
            Rilevamenti con etichetta comune e punteggio :data:`GROUND_TRUTH_SCORE`; i riquadri
            di classi escluse non compaiono.

        Raises:
            UnmappedClassError: Se un'etichetta non è nella tabella.
            SchemaValidationError: Se un riquadro non è valido.
        """
        result = []
        for box, label in boxes:
            common = self.class_map.to_common(self.class_source, label)
            if common is not None:
                result.append(Detection(box=box, label=common, score=GROUND_TRUTH_SCORE))
        return result
