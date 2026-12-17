"""BDD100K con le etichette per immagine di ``bdd100k_labels.zip`` (Adapter).

Ogni immagine ha un file JSON ``<labels_root>/<split>/<nome>.json`` con gli attributi della
scena (``weather``, ``scene``, ``timeofday``) e un solo fotogramma con gli oggetti. Gli
oggetti con ``box2d`` sono quelli del rilevamento; corsie e aree percorribili hanno solo
``poly2d`` e non danno riquadri.
"""

from __future__ import annotations

import json
from collections.abc import Collection, Iterator
from pathlib import Path

from boss_bench.data.adapters.base import DatasetAdapter, load_image
from boss_bench.data.class_map import ClassMap
from boss_bench.schema import Sample, SchemaValidationError

#: Valori dell'attributo ``weather`` (contati sullo split di validazione).
WEATHERS = ("clear", "overcast", "partly cloudy", "rainy", "snowy", "foggy", "undefined")

#: Valori dell'attributo ``timeofday`` (contati sullo split di validazione).
TIMES_OF_DAY = ("daytime", "night", "dawn/dusk", "undefined")

Box = tuple[float, float, float, float]


def _check_values(name: str, values: Collection[str] | None, allowed: tuple[str, ...]) -> frozenset[str] | None:
    if values is None:
        return None
    if isinstance(values, str):
        raise ValueError(f"{name} deve essere un insieme di valori, non il testo {values!r}")
    chosen = frozenset(values)
    if not chosen:
        raise ValueError(f"{name} non può essere vuoto")
    unknown = sorted(chosen - set(allowed))
    if unknown:
        raise ValueError(f"{name}: valori sconosciuti {unknown}, ammessi {list(allowed)}")
    return chosen


def boxes_from_bdd_label(label: dict, source: str = "") -> tuple[list[tuple[Box, str]], int]:
    """Estrae i riquadri da un file di etichette BDD100K già letto.

    Args:
        label: Contenuto del file JSON (chiavi ``name``, ``attributes``, ``frames``).
        source: Nome del file, solo per i messaggi d'errore.

    Returns:
        Le coppie ``(box, categoria BDD100K)`` in ordine di file e il numero di riquadri ad
        area nulla (``x1 == x2`` o ``y1 == y2``) scartati: non possono sovrapporsi a nessuna
        predizione e conterebbero come mancati rilevamenti.

    Raises:
        SchemaValidationError: Se il file non ha un solo fotogramma o un riquadro ha
            coordinate non ordinate.
    """
    frames = label.get("frames")
    if not isinstance(frames, list) or len(frames) != 1:
        raise SchemaValidationError(f"atteso un solo fotogramma, trovato {frames!r:.80}", path=source)
    boxes: list[tuple[Box, str]] = []
    degenerate = 0
    for obj in frames[0].get("objects", []):
        raw = obj.get("box2d")
        if raw is None:
            continue
        box = (float(raw["x1"]), float(raw["y1"]), float(raw["x2"]), float(raw["y2"]))
        if box[0] > box[2] or box[1] > box[3]:
            raise SchemaValidationError(f"riquadro con coordinate non ordinate: {box}", path=source)
        if box[0] == box[2] or box[1] == box[3]:
            degenerate += 1
            continue
        boxes.append((box, obj["category"]))
    return boxes, degenerate


class Bdd100kAdapter(DatasetAdapter):
    """Immagini di BDD100K "100K" con le etichette per immagine, filtrabili per condizione.

    Le etichette si leggono tutte alla creazione, così gli errori di formato e le classi non
    mappate emergono subito; le immagini si leggono una alla volta da :meth:`samples`, in
    ordine di nome. Il filtro su ``weather`` e ``timeofday`` sceglie le condizioni avverse
    (per esempio ``weather={"rainy"}`` o ``time_of_day={"night"}``); i due filtri si
    combinano in AND.

    Args:
        images_root: Cartella che contiene ``<split>/<nome>.jpg`` (``images/100k``).
        labels_root: Cartella che contiene ``<split>/<nome>.json`` (``100k`` di
            ``bdd100k_labels.zip``).
        split: ``train`` o ``val`` (le etichette di ``test`` non servono al banco).
        class_map: Tabella delle classi (sorgente ``bdd100k``).
        weather: Valori di ``weather`` ammessi, tra :data:`WEATHERS`; ``None`` per tutti.
        time_of_day: Valori di ``timeofday`` ammessi, tra :data:`TIMES_OF_DAY`; ``None`` per
            tutti.
        name: Nome del dataset nei risultati.
        version: Versione; predefinita quella dell'archivio delle etichette e dello split,
            con i filtri.
        license: Licenza dei dati e delle etichette.
        max_images: Se dato, solo le prime ``max_images`` immagini dopo il filtro.

    Attributes:
        degenerate_boxes: Riquadri ad area nulla scartati nelle immagini scelte.

    Raises:
        FileNotFoundError: Se mancano le cartelle o nessuna immagine supera il filtro.
        ValueError: Se un filtro ha valori sconosciuti o ``max_images`` non è positivo.
        SchemaValidationError: Se un file di etichette non è valido.
        UnmappedClassError: Se una categoria non è nella tabella delle classi.
    """

    def __init__(
        self,
        images_root: str | Path,
        labels_root: str | Path,
        split: str = "val",
        *,
        class_map: ClassMap,
        weather: Collection[str] | None = None,
        time_of_day: Collection[str] | None = None,
        name: str = "bdd100k",
        version: str | None = None,
        license: str = "BDD100K: uso educativo, di ricerca e non profit",
        max_images: int | None = None,
    ) -> None:
        self.weather = _check_values("weather", weather, WEATHERS)
        self.time_of_day = _check_values("time_of_day", time_of_day, TIMES_OF_DAY)
        if version is None:
            version = f"bdd100k_labels.zip (2018), {split}"
            if self.weather:
                version += ", weather=" + "|".join(sorted(self.weather))
            if self.time_of_day:
                version += ", timeofday=" + "|".join(sorted(self.time_of_day))
        super().__init__(
            name=name, version=version, license=license, class_map=class_map,
            class_source="bdd100k",
        )
        if max_images is not None and max_images <= 0:
            raise ValueError(f"max_images deve essere positivo, trovato {max_images}")
        self.images_dir = Path(images_root) / split
        labels_dir = Path(labels_root) / split
        for folder in (self.images_dir, labels_dir):
            if not folder.is_dir():
                raise FileNotFoundError(f"cartella non trovata: {folder}")

        self.degenerate_boxes = 0
        self._items: list[tuple[str, list[tuple[Box, str]]]] = []
        for path in sorted(labels_dir.glob("*.json")):
            try:
                label = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as error:
                raise SchemaValidationError(f"JSON non valido: {error}", path=str(path)) from error
            if label.get("name") != path.stem:
                raise SchemaValidationError(
                    f"il campo name {label.get('name')!r} non coincide con il file", path=str(path)
                )
            attributes = label.get("attributes") or {}
            if self.weather is not None and attributes.get("weather") not in self.weather:
                continue
            if self.time_of_day is not None and attributes.get("timeofday") not in self.time_of_day:
                continue
            boxes, degenerate = boxes_from_bdd_label(label, str(path))
            for _, category in boxes:  # errore esplicito subito per una classe non mappata
                class_map.to_common(self.class_source, category)
            self.degenerate_boxes += degenerate
            self._items.append((path.stem, boxes))
            if max_images is not None and len(self._items) == max_images:
                break
        if not self._items:
            raise FileNotFoundError(f"nessuna immagine di {labels_dir} supera il filtro")

    def __len__(self) -> int:
        """Numero di immagini che :meth:`samples` restituisce."""
        return len(self._items)

    def samples(self) -> Iterator[Sample]:
        """Restituisce i campioni in ordine di nome.

        Yields:
            Un :class:`~boss_bench.schema.Sample` per immagine; ``image_id`` è il nome
            BDD100K, per esempio ``b1c66a42-6f7d68ca``.

        Raises:
            FileNotFoundError: Se manca l'immagine di un'etichetta.
        """
        for image_id, boxes in self._items:
            image = load_image(self.images_dir / f"{image_id}.jpg")
            yield Sample(image_id=image_id, image=image, ground_truth=self.ground_truth(boxes))
