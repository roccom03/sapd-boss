"""Dataset con annotazioni Cityscapes: Foggy Cityscapes (Adapter)."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

from boss_bench.data.adapters.base import DatasetAdapter, load_image
from boss_bench.data.class_map import ClassMap
from boss_bench.schema import Detection, Sample

#: Classi di Cityscapes con istanze separate: id della classe -> nome (``labels.py`` di
#: cityscapesScripts, verificato sui poligoni dello split di validazione).
INSTANCE_CLASSES = {
    24: "person",
    25: "rider",
    26: "car",
    27: "truck",
    28: "bus",
    29: "caravan",
    30: "trailer",
    31: "train",
    32: "motorcycle",
    33: "bicycle",
}

#: Densità della nebbia disponibili in Foggy Cityscapes (coefficiente di attenuazione beta).
FOGGY_BETAS = ("0.005", "0.01", "0.02")

GT_SUFFIX = "_gtFine_instanceIds.png"


def boxes_from_instance_ids(instance_ids: np.ndarray) -> list[tuple[tuple[float, float, float, float], str]]:
    """Ricava i riquadri delle istanze da una mappa ``instanceIds`` di Cityscapes.

    Un pixel vale ``id_classe * 1000 + n`` se appartiene all'istanza ``n``; i valori sotto
    1000 sono regioni senza istanze separate (sfondo o gruppi come ``cargroup``) e non danno
    riquadri. Il riquadro copre la parte visibile dell'istanza, dal bordo sinistro del primo
    pixel al bordo destro dell'ultimo: ``[x_min, y_min, x_max + 1, y_max + 1]``.

    Args:
        instance_ids: Mappa intera ``(H, W)``.

    Returns:
        Coppie ``(box, nome della classe Cityscapes)``, in ordine di valore dell'istanza.

    Raises:
        ValueError: Se la mappa non è bidimensionale o contiene un'istanza di classe ignota.
    """
    if instance_ids.ndim != 2:
        raise ValueError(f"mappa instanceIds attesa (H, W), trovata {instance_ids.shape}")
    boxes = []
    for value in np.unique(instance_ids):
        if value < 1000:
            continue
        class_id = int(value) // 1000
        if class_id not in INSTANCE_CLASSES:
            raise ValueError(f"istanza {int(value)} di classe Cityscapes sconosciuta ({class_id})")
        rows = np.flatnonzero((instance_ids == value).any(axis=1))
        cols = np.flatnonzero((instance_ids == value).any(axis=0))
        box = (float(cols[0]), float(rows[0]), float(cols[-1] + 1), float(rows[-1] + 1))
        boxes.append((box, INSTANCE_CLASSES[class_id]))
    return boxes


def group_boxes_from_instance_ids(instance_ids: np.ndarray) -> list[tuple[tuple[float, float, float, float], str]]:
    """Ricava i riquadri delle regioni di gruppo (per esempio ``cargroup``) da una mappa ``instanceIds``.

    Un pixel con il solo id di una classe con istanze (``24`` per ``person``, ``26`` per
    ``car`` e così via, sotto 1000) appartiene a un gruppo di oggetti annotati insieme. Ogni
    regione connessa (8-connessione) di una classe dà un riquadro, con la stessa convenzione di
    :func:`boxes_from_instance_ids`.

    Args:
        instance_ids: Mappa intera ``(H, W)``.

    Returns:
        Coppie ``(box, nome della classe Cityscapes)``, in ordine di classe e di regione.

    Raises:
        ValueError: Se la mappa non è bidimensionale.
    """
    if instance_ids.ndim != 2:
        raise ValueError(f"mappa instanceIds attesa (H, W), trovata {instance_ids.shape}")
    boxes = []
    for class_id, name in INSTANCE_CLASSES.items():
        mask = instance_ids == class_id
        if not mask.any():
            continue
        labels, _ = ndimage.label(mask, structure=np.ones((3, 3), dtype=int))
        for rows, cols in ndimage.find_objects(labels):
            boxes.append(((float(cols.start), float(rows.start), float(cols.stop), float(rows.stop)), name))
    return boxes


class CityscapesFormatAdapter(DatasetAdapter):
    """Legge immagini e annotazioni fini nella struttura di cartelle di Cityscapes.

    Le immagini sono in ``<images_root>/<split>/<città>/<base>_<image_suffix>.png`` e le
    annotazioni in ``<gt_root>/<split>/<città>/<base>_gtFine_instanceIds.png``. I riquadri
    vengono dalle istanze visibili (vedi :func:`boxes_from_instance_ids`); gli oggetti del
    tutto coperti da altri non hanno pixel e quindi non hanno riquadro. Le immagini escono in
    ordine alfabetico di città e nome.

    Args:
        images_root: Cartella delle immagini (quella che contiene ``<split>/``).
        gt_root: Cartella ``gtFine``.
        split: Sottoinsieme, per esempio ``val``.
        image_suffix: Parte finale del nome dell'immagine senza estensione, per esempio
            ``leftImg8bit_foggy_beta_0.02``.
        name: Nome del dataset nei risultati.
        version: Versione del dataset.
        license: Licenza del dataset.
        class_map: Tabella delle classi.
        class_source: Sorgente delle etichette nella tabella; predefinito ``cityscapes``.
        max_images: Se dato, solo le prime ``max_images`` immagini.

    Raises:
        FileNotFoundError: Se mancano le cartelle o nessuna immagine corrisponde al suffisso.
        ValueError: Se ``max_images`` non è positivo.
    """

    def __init__(
        self,
        images_root: str | Path,
        gt_root: str | Path,
        split: str,
        *,
        image_suffix: str,
        name: str,
        version: str,
        license: str,
        class_map: ClassMap,
        class_source: str = "cityscapes",
        max_images: int | None = None,
    ) -> None:
        super().__init__(
            name=name, version=version, license=license, class_map=class_map,
            class_source=class_source,
        )
        self.images_dir = Path(images_root) / split
        self.gt_dir = Path(gt_root) / split
        for folder in (self.images_dir, self.gt_dir):
            if not folder.is_dir():
                raise FileNotFoundError(f"cartella non trovata: {folder}")
        if max_images is not None and max_images <= 0:
            raise ValueError(f"max_images deve essere positivo, trovato {max_images}")
        self.image_suffix = image_suffix
        self._images = sorted(self.images_dir.glob(f"*/*_{image_suffix}.png"))
        if not self._images:
            raise FileNotFoundError(
                f"nessuna immagine *_{image_suffix}.png nelle sottocartelle di {self.images_dir}"
            )
        if max_images is not None:
            self._images = self._images[:max_images]

    def __len__(self) -> int:
        """Numero di immagini che :meth:`samples` restituisce."""
        return len(self._images)

    def _base_name(self, image_path: Path) -> str:
        return image_path.name[: -len(f"_{self.image_suffix}.png")]

    def _gt_path(self, image_path: Path) -> Path:
        return self.gt_dir / image_path.parent.name / f"{self._base_name(image_path)}{GT_SUFFIX}"

    def crowd_regions(self) -> dict[str, list[Detection]]:
        """Regioni di gruppo delle immagini (vedi :func:`group_boxes_from_instance_ids`).

        Returns:
            Da nome base dell'immagine alle regioni con etichetta comune; le immagini senza
            gruppi mancano.

        Raises:
            FileNotFoundError: Se manca l'annotazione di un'immagine.
            UnmappedClassError: Se una classe non è nella tabella delle classi.
        """
        regions = {}
        for image_path in self._images:
            gt_path = self._gt_path(image_path)
            if not gt_path.is_file():
                raise FileNotFoundError(f"annotazione non trovata: {gt_path}")
            with Image.open(gt_path) as gt:
                found = self.ground_truth(group_boxes_from_instance_ids(np.array(gt)))
            if found:
                regions[self._base_name(image_path)] = found
        return regions

    def samples(self) -> Iterator[Sample]:
        """Restituisce i campioni in ordine di città e nome.

        Yields:
            Un :class:`~boss_bench.schema.Sample` per immagine; ``image_id`` è il nome base
            Cityscapes, per esempio ``frankfurt_000000_000294``.

        Raises:
            FileNotFoundError: Se manca l'annotazione di un'immagine.
            ValueError: Se le dimensioni di immagine e annotazione non coincidono.
            UnmappedClassError: Se una classe non è nella tabella delle classi.
        """
        for image_path in self._images:
            base = self._base_name(image_path)
            gt_path = self._gt_path(image_path)
            if not gt_path.is_file():
                raise FileNotFoundError(f"annotazione non trovata: {gt_path}")
            image = load_image(image_path)
            with Image.open(gt_path) as gt:
                instance_ids = np.array(gt)
            if instance_ids.shape != image.shape[:2]:
                raise ValueError(
                    f"{base}: immagine {image.shape[:2]} e annotazione {instance_ids.shape} "
                    "di dimensioni diverse"
                )
            yield Sample(
                image_id=base,
                image=image,
                ground_truth=self.ground_truth(boxes_from_instance_ids(instance_ids)),
            )


class CityscapesAdapter(CityscapesFormatAdapter):
    """Cityscapes senza nebbia: il riferimento pulito delle stesse immagini di Foggy Cityscapes.

    Foggy Cityscapes aggiunge la nebbia alle immagini di ``leftImg8bit_trainvaltest.zip``
    con le stesse annotazioni ``gtFine``: confrontare le due versioni misura il calo dovuto
    alla sola nebbia, sulle stesse scene.

    Args:
        images_root: Cartella ``leftImg8bit`` estratta da ``leftImg8bit_trainvaltest.zip``.
        gt_root: Cartella ``gtFine`` estratta da ``gtFine_trainvaltest.zip``.
        split: ``train`` o ``val``.
        class_map: Tabella delle classi (sorgente ``cityscapes``).
        license: Licenza; quella di Cityscapes (solo uso non commerciale).
        max_images: Se dato, solo le prime ``max_images`` immagini.
    """

    def __init__(
        self,
        images_root: str | Path,
        gt_root: str | Path,
        split: str = "val",
        *,
        class_map: ClassMap,
        license: str = "Cityscapes: solo uso non commerciale",
        max_images: int | None = None,
    ) -> None:
        super().__init__(
            images_root,
            gt_root,
            split,
            image_suffix="leftImg8bit",
            name="cityscapes",
            version="leftImg8bit_trainvaltest.zip",
            license=license,
            class_map=class_map,
            max_images=max_images,
        )


class FoggyCityscapesAdapter(CityscapesFormatAdapter):
    """Foggy Cityscapes: immagini di Cityscapes con nebbia sintetica e annotazioni ``gtFine``.

    Args:
        images_root: Cartella ``leftImg8bit_foggy`` estratta dall'archivio.
        gt_root: Cartella ``gtFine`` estratta da ``gtFine_trainvaltest.zip``.
        split: ``train`` o ``val``.
        beta: Densità della nebbia, una di :data:`FOGGY_BETAS`.
        class_map: Tabella delle classi (sorgente ``cityscapes``).
        license: Licenza; quella di Cityscapes (solo uso non commerciale).
        max_images: Se dato, solo le prime ``max_images`` immagini.

    Raises:
        ValueError: Se ``beta`` non è una delle densità disponibili.
    """

    def __init__(
        self,
        images_root: str | Path,
        gt_root: str | Path,
        split: str = "val",
        *,
        beta: str = "0.02",
        class_map: ClassMap,
        license: str = "Cityscapes: solo uso non commerciale",
        max_images: int | None = None,
    ) -> None:
        if beta not in FOGGY_BETAS:
            raise ValueError(f"beta deve essere uno di {FOGGY_BETAS}, trovato {beta!r}")
        self.beta = beta
        super().__init__(
            images_root,
            gt_root,
            split,
            image_suffix=f"leftImg8bit_foggy_beta_{beta}",
            name="foggy_cityscapes",
            version=f"leftImg8bit_trainvaltest_foggy.zip, beta {beta}",
            license=license,
            class_map=class_map,
            max_images=max_images,
        )
