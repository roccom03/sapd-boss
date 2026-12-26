"""Dataset in formato Ultralytics (YOLO): HomeObjects-3K (Adapter)."""

from __future__ import annotations

from collections.abc import Iterator, Sequence
from pathlib import Path

from boss_bench.data.adapters.base import DatasetAdapter, load_image
from boss_bench.data.class_map import ClassMap
from boss_bench.schema import Sample, SchemaValidationError

#: Classi di HomeObjects-3K nell'ordine degli indici (file HomeObjects-3K.yaml del dataset).
HOMEOBJECTS_CLASSES = (
    "bed", "sofa", "chair", "table", "lamp", "tv", "laptop", "wardrobe", "window", "door",
    "potted plant", "photo frame",
)

IMAGE_SUFFIXES = (".jpg", ".jpeg", ".png", ".bmp")


class YoloFormatAdapter(DatasetAdapter):
    """Legge un dataset in formato Ultralytics: ``images/<split>/`` e ``labels/<split>/``.

    Ogni immagine ha un file ``.txt`` con lo stesso nome; ogni riga è
    ``classe cx cy w h`` con coordinate normalizzate in ``[0, 1]``, che diventano
    ``[x1, y1, x2, y2]`` in pixel. Le righe vuote si ignorano. Le immagini escono in ordine
    alfabetico di nome file.

    Args:
        root: Cartella del dataset.
        split: Sottoinsieme, per esempio ``val``.
        class_names: Nomi delle classi nell'ordine degli indici.
        name: Nome del dataset nei risultati.
        version: Versione del dataset.
        license: Licenza del dataset.
        class_map: Tabella delle classi.
        class_source: Sorgente delle etichette nella tabella; predefinito ``name``.
        max_images: Se dato, solo le prime ``max_images`` immagini.

    Raises:
        FileNotFoundError: Se mancano le cartelle delle immagini o delle etichette.
        ValueError: Se ``class_names`` è vuoto o ``max_images`` non è positivo.
    """

    def __init__(
        self,
        root: str | Path,
        split: str,
        *,
        class_names: Sequence[str],
        name: str,
        version: str,
        license: str,
        class_map: ClassMap,
        class_source: str | None = None,
        max_images: int | None = None,
    ) -> None:
        super().__init__(
            name=name, version=version, license=license, class_map=class_map,
            class_source=class_source,
        )
        self.root = Path(root)
        self.split = split
        self.images_dir = self.root / "images" / split
        self.labels_dir = self.root / "labels" / split
        for folder in (self.images_dir, self.labels_dir):
            if not folder.is_dir():
                raise FileNotFoundError(f"cartella non trovata: {folder}")
        if not class_names:
            raise ValueError("class_names non può essere vuoto")
        if max_images is not None and max_images <= 0:
            raise ValueError(f"max_images deve essere positivo, trovato {max_images}")
        self.class_names = tuple(class_names)
        self._images = sorted(
            (p for p in self.images_dir.iterdir() if p.suffix.lower() in IMAGE_SUFFIXES),
            key=lambda p: p.name,  # stesso ordine su ogni sistema: Path ordina senza maiuscole su Windows
        )
        if max_images is not None:
            self._images = self._images[:max_images]

    def __len__(self) -> int:
        """Numero di immagini che :meth:`samples` restituisce."""
        return len(self._images)

    def _read_labels(
        self, path: Path, width: int, height: int
    ) -> list[tuple[tuple[float, float, float, float], str]]:
        if not path.is_file():
            raise FileNotFoundError(f"file delle etichette non trovato: {path}")
        boxes = []
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            fields = line.split()
            if not fields:
                continue
            if len(fields) != 5:
                raise SchemaValidationError(
                    f"attesi 5 valori 'classe cx cy w h', trovati {len(fields)}", line=number, path=path
                )
            try:
                index = int(fields[0])
                cx, cy, w, h = (float(v) for v in fields[1:])
            except ValueError as error:
                raise SchemaValidationError(f"valore non numerico: {error}", line=number, path=path) from error
            if not 0 <= index < len(self.class_names):
                raise SchemaValidationError(
                    f"indice di classe {index} fuori dalle {len(self.class_names)} classi",
                    line=number, path=path,
                )
            box = (
                (cx - w / 2) * width,
                (cy - h / 2) * height,
                (cx + w / 2) * width,
                (cy + h / 2) * height,
            )
            boxes.append((box, self.class_names[index]))
        return boxes

    def samples(self) -> Iterator[Sample]:
        """Restituisce i campioni in ordine alfabetico di nome file.

        Yields:
            Un :class:`~boss_bench.schema.Sample` per immagine; ``image_id`` è il nome del file
            senza estensione.

        Raises:
            FileNotFoundError: Se manca il file delle etichette di un'immagine.
            SchemaValidationError: Se una riga delle etichette non è valida.
            UnmappedClassError: Se una classe non è nella tabella delle classi.
        """
        for image_path in self._images:
            image = load_image(image_path)
            height, width = image.shape[:2]
            boxes = self._read_labels(self.labels_dir / f"{image_path.stem}.txt", width, height)
            yield Sample(
                image_id=image_path.stem, image=image, ground_truth=self.ground_truth(boxes)
            )


class HomeObjectsAdapter(YoloFormatAdapter):
    """HomeObjects-3K di Ultralytics: interni domestici, 12 classi, formato Ultralytics.

    Args:
        root: Cartella del dataset estratto (con ``images/`` e ``labels/``).
        split: ``train`` o ``val``.
        class_map: Tabella delle classi (sorgente ``homeobjects``).
        version: Versione del dataset.
        license: Licenza del dataset; quella del file LICENSE.txt dell'archivio.
        max_images: Se dato, solo le prime ``max_images`` immagini.
    """

    def __init__(
        self,
        root: str | Path,
        split: str = "val",
        *,
        class_map: ClassMap,
        version: str = "homeobjects-3K.zip (Ultralytics assets v0.0.0)",
        license: str = "AGPL-3.0",
        max_images: int | None = None,
    ) -> None:
        super().__init__(
            root,
            split,
            class_names=HOMEOBJECTS_CLASSES,
            name="homeobjects",
            version=version,
            license=license,
            class_map=class_map,
            max_images=max_images,
        )
