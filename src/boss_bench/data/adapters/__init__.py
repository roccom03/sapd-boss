"""Adattatori dei dataset dietro l'interfaccia comune :class:`DatasetAdapter` (pattern Adapter).

* :class:`AcdcAdapter`: ACDC, condizioni avverse reali e riferimenti degli stessi luoghi;
* :class:`Bdd100kAdapter`: BDD100K con le etichette per immagine, filtrabile per meteo e ora;
* :class:`CocoAdapter`: annotazioni in formato COCO (COCO e, tramite :class:`AcdcAdapter`, ACDC);
* :class:`ExDarkAdapter`: ExDark con le annotazioni bbGt, filtrabile per suddivisione e luce;
* :class:`CityscapesFormatAdapter`, :class:`CityscapesAdapter` e :class:`FoggyCityscapesAdapter`: annotazioni Cityscapes;
* :class:`YoloFormatAdapter` e :class:`HomeObjectsAdapter`: formato Ultralytics.
"""

from boss_bench.data.adapters.acdc import ACDC_CONDITIONS, ACDC_SPLITS, AcdcAdapter, acdc_base_name
from boss_bench.data.adapters.base import IMAGE_DECODING, DatasetAdapter, load_image
from boss_bench.data.adapters.bdd100k import (
    TIMES_OF_DAY,
    WEATHERS,
    Bdd100kAdapter,
    boxes_from_bdd_label,
)
from boss_bench.data.adapters.cityscapes import (
    FOGGY_BETAS,
    CityscapesAdapter,
    CityscapesFormatAdapter,
    FoggyCityscapesAdapter,
    boxes_from_instance_ids,
    group_boxes_from_instance_ids,
)
from boss_bench.data.adapters.coco import CocoAdapter
from boss_bench.data.adapters.exdark import (
    EXDARK_CLASSES,
    EXDARK_LIGHTING,
    EXDARK_SPLITS,
    ExDarkAdapter,
    boxes_from_bbgt,
    read_image_list,
)
from boss_bench.data.adapters.yolo import HOMEOBJECTS_CLASSES, HomeObjectsAdapter, YoloFormatAdapter

__all__ = [
    "ACDC_CONDITIONS",
    "ACDC_SPLITS",
    "AcdcAdapter",
    "acdc_base_name",
    "TIMES_OF_DAY",
    "WEATHERS",
    "Bdd100kAdapter",
    "boxes_from_bdd_label",
    "FOGGY_BETAS",
    "CityscapesAdapter",
    "CityscapesFormatAdapter",
    "FoggyCityscapesAdapter",
    "boxes_from_instance_ids",
    "group_boxes_from_instance_ids",
    "HOMEOBJECTS_CLASSES",
    "IMAGE_DECODING",
    "CocoAdapter",
    "EXDARK_CLASSES",
    "EXDARK_LIGHTING",
    "EXDARK_SPLITS",
    "ExDarkAdapter",
    "boxes_from_bbgt",
    "read_image_list",
    "DatasetAdapter",
    "HomeObjectsAdapter",
    "YoloFormatAdapter",
    "load_image",
]
