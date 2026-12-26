"""Dataset in formato COCO: COCO e, con :class:`~boss_bench.data.adapters.acdc.AcdcAdapter`, ACDC (Adapter)."""

from __future__ import annotations

import json
from collections.abc import Iterator
from pathlib import Path
from typing import Any

from boss_bench.data.adapters.base import DatasetAdapter, load_image
from boss_bench.data.class_map import ClassMap
from boss_bench.schema import Detection, Sample, SchemaValidationError


class CocoAdapter(DatasetAdapter):
    """Legge un file di annotazioni COCO (``instances_*.json``) e la cartella delle immagini.

    I riquadri COCO ``[x, y, w, h]`` diventano ``[x1, y1, x2, y2]``. Le immagini escono in
    ordine di ``id`` crescente; quelle senza annotazioni escono con verità di riferimento
    vuota.

    Le annotazioni ``iscrowd = 1`` marcano gruppi di oggetti non separabili. Il formato
    ``boss.perception/0.1`` non ha un campo per segnalarle, quindi si scartano
    (``include_crowd=False``, predefinito) oppure si tengono come riquadri normali; in ogni
    caso :meth:`crowd_regions` le restituisce a parte.

    Args:
        annotations: File JSON delle annotazioni.
        images_dir: Cartella delle immagini (i ``file_name`` del JSON sono relativi a questa).
        name: Nome del dataset nei risultati.
        version: Versione o sottoinsieme, per esempio ``val2017``.
        license: Licenza del dataset.
        class_map: Tabella delle classi.
        class_source: Sorgente delle etichette nella tabella; predefinito ``name``.
        include_crowd: Se tenere le annotazioni ``iscrowd``.
        max_images: Se dato, solo le prime ``max_images`` immagini per ``id``.

    Raises:
        FileNotFoundError: Se il file delle annotazioni o la cartella mancano.
        SchemaValidationError: Se il JSON non ha la struttura COCO attesa.
    """

    def __init__(
        self,
        annotations: str | Path,
        images_dir: str | Path,
        *,
        name: str = "coco",
        version: str,
        license: str,
        class_map: ClassMap,
        class_source: str | None = None,
        include_crowd: bool = False,
        max_images: int | None = None,
    ) -> None:
        super().__init__(
            name=name, version=version, license=license, class_map=class_map,
            class_source=class_source,
        )
        self.annotations_path = Path(annotations)
        self.images_dir = Path(images_dir)
        if not self.annotations_path.is_file():
            raise FileNotFoundError(f"annotazioni COCO non trovate: {self.annotations_path}")
        if not self.images_dir.is_dir():
            raise FileNotFoundError(f"cartella delle immagini non trovata: {self.images_dir}")
        if max_images is not None and max_images <= 0:
            raise ValueError(f"max_images deve essere positivo, trovato {max_images}")
        self.include_crowd = include_crowd
        self.max_images = max_images
        self._images, self._boxes, self._crowd = self._read()

    def _error(self, message: str, field: str | None = None) -> SchemaValidationError:
        return SchemaValidationError(message, field=field, path=self.annotations_path)

    def _read(
        self,
    ) -> tuple[
        list[dict[str, Any]],
        dict[int, list[tuple[tuple[float, ...], str]]],
        dict[int, list[tuple[tuple[float, ...], str]]],
    ]:
        data = json.loads(self.annotations_path.read_text(encoding="utf-8"))
        for key in ("images", "annotations", "categories"):
            if not isinstance(data.get(key), list):
                raise self._error(f"manca l'elenco {key!r}", field=key)
        categories = {}
        for i, cat in enumerate(data["categories"]):
            if not isinstance(cat, dict) or "id" not in cat or "name" not in cat:
                raise self._error("categoria senza id o name", field=f"categories[{i}]")
            categories[cat["id"]] = cat["name"]
        images = {}
        for i, img in enumerate(data["images"]):
            if not isinstance(img, dict) or not {"id", "file_name"} <= img.keys():
                raise self._error("immagine senza id o file_name", field=f"images[{i}]")
            if img["id"] in images:
                raise self._error(f"id immagine ripetuto: {img['id']}", field=f"images[{i}].id")
            images[img["id"]] = img
        boxes: dict[int, list[tuple[tuple[float, ...], str]]] = {k: [] for k in images}
        crowd: dict[int, list[tuple[tuple[float, ...], str]]] = {k: [] for k in images}
        for i, ann in enumerate(data["annotations"]):
            where = f"annotations[{i}]"
            if not isinstance(ann, dict) or not {"image_id", "category_id", "bbox"} <= ann.keys():
                raise self._error("annotazione senza image_id, category_id o bbox", field=where)
            if ann["image_id"] not in images:
                raise self._error(f"image_id {ann['image_id']} sconosciuto", field=where)
            if ann["category_id"] not in categories:
                raise self._error(f"category_id {ann['category_id']} sconosciuto", field=where)
            bbox = ann["bbox"]
            if not isinstance(bbox, list) or len(bbox) != 4:
                raise self._error("bbox deve avere quattro valori [x, y, w, h]", field=f"{where}.bbox")
            x, y, w, h = bbox
            if w < 0 or h < 0:
                raise self._error(f"bbox con larghezza o altezza negativa: {bbox}", field=f"{where}.bbox")
            entry = ((x, y, x + w, y + h), categories[ann["category_id"]])
            if ann.get("iscrowd", 0):
                crowd[ann["image_id"]].append(entry)
                if not self.include_crowd:
                    continue
            boxes[ann["image_id"]].append(entry)
        ordered = [images[k] for k in sorted(images)]
        if self.max_images is not None:
            ordered = ordered[: self.max_images]
        return ordered, boxes, crowd

    def __len__(self) -> int:
        """Numero di immagini che :meth:`samples` restituisce."""
        return len(self._images)

    def _image_id(self, image: dict[str, Any]) -> str:
        """Identificativo del campione per un'immagine del JSON; qui l'``id`` COCO.

        Le sottoclassi lo ridefiniscono quando serve un identificativo diverso.

        Args:
            image: Voce dell'elenco ``images`` del JSON.

        Returns:
            L'identificativo come stringa.
        """
        return str(image["id"])

    def crowd_regions(self) -> dict[str, list[Detection]]:
        """Annotazioni ``iscrowd`` delle immagini lette, con etichetta comune.

        Returns:
            Da identificativo del campione (:meth:`_image_id`) alle regioni; le immagini
            senza annotazioni ``iscrowd`` mancano.

        Raises:
            UnmappedClassError: Se una categoria non è nella tabella delle classi.
        """
        regions = {}
        for img in self._images:
            found = self.ground_truth(self._crowd[img["id"]])
            if found:
                regions[self._image_id(img)] = found
        return regions

    def samples(self) -> Iterator[Sample]:
        """Restituisce i campioni in ordine di ``id`` dell'immagine.

        Yields:
            Un :class:`~boss_bench.schema.Sample` per immagine; ``image_id`` viene da
            :meth:`_image_id`, cioè l'``id`` COCO salvo ridefinizioni.

        Raises:
            FileNotFoundError: Se un'immagine elencata nel JSON manca.
            UnmappedClassError: Se una categoria non è nella tabella delle classi.
        """
        for img in self._images:
            yield Sample(
                image_id=self._image_id(img),
                image=load_image(self.images_dir / img["file_name"]),
                ground_truth=self.ground_truth(self._boxes[img["id"]]),
            )
