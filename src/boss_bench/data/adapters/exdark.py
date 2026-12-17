"""ExDark (Exclusively Dark): immagini in scarsa illuminazione con annotazioni bbGt (Adapter).

Il dataset ha una cartella per classe d'immagine sia per le foto (``ExDark/<Classe>/``) sia
per le annotazioni (``ExDark_Annno/<Classe>/<nome immagine>.txt``). Ogni file di
annotazione è nel formato bbGt versione 3 di Piotr's Computer Vision Matlab Toolbox: una
riga d'intestazione ``% bbGt version=3`` e poi una riga per oggetto con 12 campi
``classe l t w h occ ol ot ow oh ign ang``, dove ``l t w h`` è il riquadro in pixel.

Il file ``imageclasslist.txt`` del repository ufficiale dà per ogni immagine la classe, il
tipo di illuminazione, interno o esterno e la suddivisione usata nel paper (train, val,
test): serve per filtrare le immagini.
"""

from __future__ import annotations

from collections.abc import Collection, Iterator
from pathlib import Path

from PIL import Image

from boss_bench.data.adapters.base import DatasetAdapter, load_image
from boss_bench.data.class_map import ClassMap
from boss_bench.schema import Sample, SchemaValidationError

#: Suddivisioni del paper, con il codice di ``imageclasslist.txt``.
EXDARK_SPLITS = {"train": 1, "val": 2, "test": 3}

#: Tipi di illuminazione, nell'ordine dei codici 1-10 di ``imageclasslist.txt``.
EXDARK_LIGHTING = (
    "low", "ambient", "object", "single", "weak", "strong", "screen", "window", "shadow", "twilight",
)

#: Le 12 classi annotate, come compaiono nei file bbGt e nei nomi delle cartelle.
EXDARK_CLASSES = (
    "Bicycle", "Boat", "Bottle", "Bus", "Car", "Cat", "Chair", "Cup", "Dog", "Motorbike", "People", "Table",
)

BBGT_HEADER = "% bbGt version=3"

Box = tuple[float, float, float, float]


def boxes_from_bbgt(text: str, source: str = "") -> list[tuple[Box, str]]:
    """Legge un file di annotazioni bbGt versione 3.

    Args:
        text: Contenuto del file.
        source: Nome del file, solo per i messaggi d'errore.

    Returns:
        Le coppie ``(box, classe ExDark)`` in ordine di file, con ``box`` in
        ``[x1, y1, x2, y2]`` (da ``[l, t, w, h]``), non ancora tagliate al bordo.

    Raises:
        SchemaValidationError: Se manca l'intestazione, una riga non ha 12 campi, un numero
            non è valido, un riquadro ha larghezza o altezza non positiva o un oggetto è
            marcato ``ign`` (il formato ``boss.perception/0.1`` non sa rappresentarlo).
    """
    lines = text.splitlines()
    if not lines or lines[0].strip() != BBGT_HEADER:
        raise SchemaValidationError(f"manca l'intestazione {BBGT_HEADER!r}", path=source)
    boxes: list[tuple[Box, str]] = []
    for number, line in enumerate(lines[1:], start=2):
        fields = line.split()
        if not fields:
            continue
        where = f"riga {number}"
        if len(fields) != 12:
            raise SchemaValidationError(f"attesi 12 campi, trovati {len(fields)}", field=where, path=source)
        try:
            left, top, width, height = (float(v) for v in fields[1:5])
            ignore = int(fields[10])
        except ValueError as error:
            raise SchemaValidationError(f"numero non valido: {error}", field=where, path=source) from error
        if width <= 0 or height <= 0:
            raise SchemaValidationError(
                f"riquadro con larghezza o altezza non positiva: {fields[1:5]}", field=where, path=source
            )
        if ignore != 0:
            raise SchemaValidationError("oggetto marcato ign, non gestito", field=where, path=source)
        boxes.append(((left, top, left + width, top + height), fields[0]))
    return boxes


def _clip(box: Box, width: int, height: int) -> Box:
    return (
        min(max(box[0], 0.0), width), min(max(box[1], 0.0), height),
        min(max(box[2], 0.0), width), min(max(box[3], 0.0), height),
    )


def _check_values(name: str, values: Collection[str] | None, allowed: Collection[str]) -> frozenset[str] | None:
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


def read_image_list(path: str | Path) -> dict[str, dict[str, str]]:
    """Legge ``imageclasslist.txt`` di ExDark.

    Args:
        path: File della lista (intestazione ``Name | Class | Light | In/Out |
            Train/Val/Test`` e una riga di cinque campi per immagine).

    Returns:
        Per ogni nome d'immagine in minuscolo: ``class`` (tra :data:`EXDARK_CLASSES`),
        ``lighting`` (tra :data:`EXDARK_LIGHTING`), ``place`` (``indoor`` o ``outdoor``) e
        ``split`` (tra le chiavi di :data:`EXDARK_SPLITS`).

    Raises:
        FileNotFoundError: Se il file non esiste.
        SchemaValidationError: Se una riga non è valida o un nome è ripetuto.
    """
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"lista delle immagini ExDark non trovata: {path}")
    splits = {code: name for name, code in EXDARK_SPLITS.items()}
    result: dict[str, dict[str, str]] = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines()[1:], start=2):
        fields = line.split()
        if not fields:
            continue
        where = f"riga {number}"
        try:
            name, image_class, lighting, place, split = fields[0], *(int(v) for v in fields[1:])
            entry = {
                "class": EXDARK_CLASSES[image_class - 1],
                "lighting": EXDARK_LIGHTING[lighting - 1],
                "place": ("indoor", "outdoor")[place - 1],
                "split": splits[split],
            }
            if min(image_class, lighting, place) < 1:
                raise IndexError("codice minore di 1")
        except (ValueError, IndexError, KeyError) as error:
            raise SchemaValidationError(f"riga non valida {line!r}: {error}", field=where, path=path) from error
        if name.lower() in result:
            raise SchemaValidationError(f"immagine ripetuta: {name}", field=where, path=path)
        result[name.lower()] = entry
    return result


class ExDarkAdapter(DatasetAdapter):
    """Immagini di ExDark con le annotazioni bbGt, filtrabili per suddivisione e illuminazione.

    Le annotazioni e le dimensioni delle immagini si leggono tutte alla creazione, così gli
    errori di formato, i file mancanti e le classi non mappate emergono subito; le immagini
    si leggono una alla volta da :meth:`samples`, in ordine di nome.

    Il nome dell'immagine si cerca senza distinguere maiuscole e minuscole, perché nel
    dataset originale l'annotazione ``2015_00391.jpg.txt`` descrive ``2015_00391.JPG``. I
    riquadri che escono dall'immagine (di pochi pixel, per imprecisione dello strumento di
    annotazione) si tagliano al bordo. Un'immagine con il file di annotazione vuoto si
    scarta: in ExDark ogni immagine contiene almeno un oggetto della sua classe, quindi un
    file vuoto è un'annotazione mancante.

    Args:
        root: Cartella che contiene ``ExDark/`` e ``ExDark_Annno/``.
        class_map: Tabella delle classi (sorgente ``exdark``).
        image_list: File ``imageclasslist.txt``; predefinito ``root/imageclasslist.txt``.
            Serve solo con ``split`` o ``lighting``.
        split: Suddivisione del paper, tra le chiavi di :data:`EXDARK_SPLITS`; ``None`` per
            tutte le immagini.
        lighting: Tipi di illuminazione ammessi, tra :data:`EXDARK_LIGHTING`; ``None`` per
            tutti.
        name: Nome del dataset nei risultati.
        version: Versione; predefinita quella del dataset con i filtri.
        license: Licenza del dataset.
        max_images: Se dato, solo le prime ``max_images`` immagini dopo il filtro.

    Attributes:
        clipped_boxes: Riquadri tagliati al bordo nelle immagini scelte.
        empty_annotations: Nomi delle immagini scelte scartate perché il loro file di
            annotazione non ha riquadri.

    Raises:
        FileNotFoundError: Se mancano le cartelle, la lista o un'immagine, o se nessuna
            immagine supera il filtro.
        ValueError: Se un filtro ha valori sconosciuti o ``max_images`` non è positivo.
        SchemaValidationError: Se un'annotazione o la lista non sono valide, un riquadro
            resta vuoto dopo il taglio o due file hanno lo stesso nome.
        UnmappedClassError: Se una classe non è nella tabella delle classi.
    """

    def __init__(
        self,
        root: str | Path,
        *,
        class_map: ClassMap,
        image_list: str | Path | None = None,
        split: str | None = None,
        lighting: Collection[str] | None = None,
        name: str = "exdark",
        version: str | None = None,
        license: str = "ExDark Dataset Research Use Terms 1.0: solo ricerca accademica non commerciale",
        max_images: int | None = None,
    ) -> None:
        if split is not None and split not in EXDARK_SPLITS:
            raise ValueError(f"split sconosciuto {split!r}, ammessi {list(EXDARK_SPLITS)}")
        self.split = split
        self.lighting = _check_values("lighting", lighting, EXDARK_LIGHTING)
        if version is None:
            version = "ExDark.zip (2022), " + (split or "tutte le immagini")
            if self.lighting:
                version += ", lighting=" + "|".join(sorted(self.lighting))
        super().__init__(
            name=name, version=version, license=license, class_map=class_map, class_source="exdark",
        )
        if max_images is not None and max_images <= 0:
            raise ValueError(f"max_images deve essere positivo, trovato {max_images}")
        root = Path(root)
        images_root, labels_root = root / "ExDark", root / "ExDark_Annno"
        for folder in (images_root, labels_root):
            if not folder.is_dir():
                raise FileNotFoundError(f"cartella non trovata: {folder}")
        info = None
        if split is not None or self.lighting is not None:
            info = read_image_list(image_list if image_list is not None else root / "imageclasslist.txt")

        images = self._index_images(images_root)
        annotations = sorted(labels_root.glob("*/*.txt"), key=lambda p: p.name.lower())
        self.clipped_boxes = 0
        self.empty_annotations: list[str] = []
        self._items: list[tuple[str, Path, list[tuple[Box, str]]]] = []
        seen: set[str] = set()
        for path in annotations:
            key = (path.parent.name, path.name[: -len(".txt")].lower())
            image = images.pop(key, None)
            if image is None:
                raise FileNotFoundError(f"immagine dell'annotazione non trovata: {path}")
            image_id = image.stem
            if image_id in seen:
                raise SchemaValidationError(f"nome d'immagine ripetuto: {image_id}", path=str(path))
            seen.add(image_id)
            if info is not None:
                entry = info.get(image.name.lower())
                if entry is None:
                    raise SchemaValidationError(f"{image.name} non è nella lista delle immagini", path=str(path))
                if split is not None and entry["split"] != split:
                    continue
                if self.lighting is not None and entry["lighting"] not in self.lighting:
                    continue
            boxes = boxes_from_bbgt(path.read_text(encoding="utf-8"), str(path))
            if not boxes:
                self.empty_annotations.append(image_id)
                continue
            for _, label in boxes:  # errore esplicito subito per una classe non mappata
                class_map.to_common(self.class_source, label)
            with Image.open(image) as opened:
                width, height = opened.size
            clipped = []
            for box, label in boxes:
                inside = _clip(box, width, height)
                if inside != box:
                    self.clipped_boxes += 1
                if inside[0] >= inside[2] or inside[1] >= inside[3]:
                    raise SchemaValidationError(
                        f"riquadro {box} fuori dall'immagine {width}x{height}", path=str(path)
                    )
                clipped.append((inside, label))
            self._items.append((image_id, image, clipped))
            if max_images is not None and len(self._items) == max_images:
                break
        if max_images is None and images:
            extra = sorted(str(p) for p in images.values())
            raise FileNotFoundError(f"{len(extra)} immagini senza annotazione, per esempio {extra[0]}")
        if not self._items:
            raise FileNotFoundError(f"nessuna immagine di {root} supera il filtro")

    @staticmethod
    def _index_images(images_root: Path) -> dict[tuple[str, str], Path]:
        index: dict[tuple[str, str], Path] = {}
        for path in images_root.glob("*/*"):
            if not path.is_file():
                continue
            key = (path.parent.name, path.name.lower())
            if key in index:
                raise SchemaValidationError(
                    f"due immagini con lo stesso nome a meno delle maiuscole: {index[key]} e {path}"
                )
            index[key] = path
        return index

    def __len__(self) -> int:
        """Numero di immagini che :meth:`samples` restituisce."""
        return len(self._items)

    def samples(self) -> Iterator[Sample]:
        """Restituisce i campioni in ordine di nome.

        Yields:
            Un :class:`~boss_bench.schema.Sample` per immagine; ``image_id`` è il nome del
            file senza estensione, per esempio ``2015_00001``.

        Raises:
            FileNotFoundError: Se un'immagine è stata rimossa dopo la creazione.
        """
        for image_id, image, boxes in self._items:
            yield Sample(image_id=image_id, image=load_image(image), ground_truth=self.ground_truth(boxes))
