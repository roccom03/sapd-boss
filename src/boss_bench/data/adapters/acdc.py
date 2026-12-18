"""ACDC: immagini reali con nebbia, notte, pioggia e neve, e riferimenti degli stessi luoghi (Adapter)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from boss_bench.data.adapters.coco import CocoAdapter
from boss_bench.data.class_map import ClassMap
from boss_bench.schema import SchemaValidationError

#: Condizioni avverse di ACDC, come nei nomi delle cartelle.
ACDC_CONDITIONS = ("fog", "night", "rain", "snow")

#: Suddivisioni con le annotazioni pubbliche (quelle del test non sono distribuite).
ACDC_SPLITS = ("train", "val")

#: Parte finale del nome delle immagini anonimizzate: avverse e di riferimento.
ADVERSE_SUFFIX = "_rgb_anon.png"
REFERENCE_SUFFIX = "_rgb_ref_anon.png"


def acdc_base_name(file_name: str) -> str:
    """Nome base di un'immagine ACDC, uguale per l'immagine avversa e il suo riferimento.

    Per esempio ``fog/val/GP020475/GP020475_frame_000130_rgb_anon.png`` e
    ``fog/val_ref/GP020475/GP020475_frame_000130_rgb_ref_anon.png`` danno entrambi
    ``GP020475_frame_000130``.

    Args:
        file_name: Il ``file_name`` del JSON delle annotazioni.

    Returns:
        Il nome base.

    Raises:
        ValueError: Se il nome non termina con uno dei due suffissi delle immagini anonimizzate.
    """
    name = Path(file_name).name
    for suffix in (REFERENCE_SUFFIX, ADVERSE_SUFFIX):
        if name.endswith(suffix):
            return name[: -len(suffix)]
    raise ValueError(f"nome di immagine ACDC inatteso: {file_name}")


class AcdcAdapter(CocoAdapter):
    """ACDC (Adverse Conditions Dataset with Correspondences), annotazioni di rilevamento.

    ACDC fotografa gli stessi percorsi due volte: in una condizione avversa (nebbia, notte,
    pioggia o neve) e con buona luce e cielo sereno. Le annotazioni di rilevamento sono in
    formato COCO, una per condizione per le immagini avverse e una sola per tutti i
    riferimenti, che sono annotati solo per metà. Con ``paired=True`` (predefinito) l'adattatore
    restituisce solo le immagini che hanno entrambe le versioni annotate, così il confronto
    tra condizione avversa e riferimento avviene sugli stessi luoghi.

    L'identificativo dei campioni è il nome base (:func:`acdc_base_name`), uguale nelle due
    versioni: un'immagine avversa e il suo riferimento hanno lo stesso ``image_id``.

    Si usano le immagini anonimizzate (``rgb_anon``), le sole distribuite senza richiesta.

    Args:
        root: Cartella che contiene ``rgb_anon/`` e ``gt_detection/`` estratte dagli zip.
        condition: Una di :data:`ACDC_CONDITIONS`.
        split: Una di :data:`ACDC_SPLITS`; predefinito ``val``.
        reference: Se ``True`` le immagini di riferimento della condizione, altrimenti quelle
            avverse.
        paired: Se ``True`` solo le immagini avverse con il riferimento annotato. Non cambia
            nulla con ``reference=True``, perché ogni riferimento annotato ha la sua immagine
            avversa.
        class_map: Tabella delle classi (sorgente ``cityscapes``: ACDC usa le classi con
            istanze di Cityscapes).
        license: Licenza; quella di ETH Zurich per ACDC.
        include_crowd: Se tenere le annotazioni ``iscrowd``.
        max_images: Se dato, solo le prime ``max_images`` immagini dopo il filtro.

    Raises:
        ValueError: Se condizione, suddivisione o ``max_images`` non sono validi.
        FileNotFoundError: Se mancano un file delle annotazioni o la cartella delle immagini.
        SchemaValidationError: Se un JSON non ha la struttura attesa o non contiene immagini
            della condizione.
    """

    def __init__(
        self,
        root: str | Path,
        condition: str,
        split: str = "val",
        *,
        reference: bool = False,
        paired: bool = True,
        class_map: ClassMap,
        license: str = "ACDC: licenza ETH Zurich, solo uso non commerciale, niente ridistribuzione",
        include_crowd: bool = False,
        max_images: int | None = None,
    ) -> None:
        if condition not in ACDC_CONDITIONS:
            raise ValueError(f"condizione ACDC {condition!r} non valida, attese {ACDC_CONDITIONS}")
        if split not in ACDC_SPLITS:
            raise ValueError(f"suddivisione ACDC {split!r} non valida, attese {ACDC_SPLITS}")
        if max_images is not None and max_images <= 0:
            raise ValueError(f"max_images deve essere positivo, trovato {max_images}")
        root = Path(root)
        gt_dir = root / "gt_detection"
        reference_file = gt_dir / f"instancesonly_{split}_gt_ref_detection.json"
        if reference:
            annotations = reference_file
        else:
            annotations = gt_dir / condition / f"instancesonly_{condition}_{split}_gt_detection.json"
        kind = f"{split}_ref" if reference else split
        super().__init__(
            annotations,
            root / "rgb_anon",
            name="acdc",
            version=f"rgb_anon_trainvaltest.zip, {condition}, {kind}" + (", coppie" if paired else ""),
            license=license,
            class_map=class_map,
            class_source="cityscapes",
            include_crowd=include_crowd,
        )
        self.condition = condition
        self.reference = reference
        self.paired = paired
        images = [img for img in self._images if img["file_name"].startswith(f"{condition}/{kind}/")]
        if not images:
            raise self._error(f"nessuna immagine di {condition}/{kind} nelle annotazioni", field="images")
        if paired and not reference:
            with_reference = self._reference_names(reference_file)
            images = [img for img in images if acdc_base_name(img["file_name"]) in with_reference]
            if not images:
                raise self._error(f"nessuna immagine di {condition}/{kind} con il riferimento annotato")
        if max_images is not None:
            images = images[:max_images]
        self._images = images

    def _reference_names(self, reference_file: Path) -> set[str]:
        """Nomi base dei riferimenti annotati della condizione."""
        if not reference_file.is_file():
            raise FileNotFoundError(f"annotazioni dei riferimenti ACDC non trovate: {reference_file}")
        data = json.loads(reference_file.read_text(encoding="utf-8"))
        if not isinstance(data.get("images"), list):
            raise SchemaValidationError("manca l'elenco 'images'", field="images", path=reference_file)
        return {
            acdc_base_name(img["file_name"])
            for img in data["images"]
            if isinstance(img, dict) and str(img.get("file_name", "")).startswith(f"{self.condition}/")
        }

    def _image_id(self, image: dict[str, Any]) -> str:
        """Il nome base, uguale per l'immagine avversa e il suo riferimento."""
        return acdc_base_name(image["file_name"])
