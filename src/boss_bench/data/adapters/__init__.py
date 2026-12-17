"""Adattatori dei dataset dietro l'interfaccia comune :class:`DatasetAdapter` (pattern Adapter).

* :class:`CocoAdapter`: annotazioni in formato COCO (COCO; ACDC dopo la conversione dei poligoni);
* :class:`CityscapesFormatAdapter` e :class:`FoggyCityscapesAdapter`: annotazioni Cityscapes;
* :class:`YoloFormatAdapter` e :class:`HomeObjectsAdapter`: formato Ultralytics.
"""

from boss_bench.data.adapters.base import IMAGE_DECODING, DatasetAdapter, load_image
from boss_bench.data.adapters.cityscapes import (
    FOGGY_BETAS,
    CityscapesFormatAdapter,
    FoggyCityscapesAdapter,
    boxes_from_instance_ids,
)
from boss_bench.data.adapters.coco import CocoAdapter
from boss_bench.data.adapters.yolo import HOMEOBJECTS_CLASSES, HomeObjectsAdapter, YoloFormatAdapter

__all__ = [
    "FOGGY_BETAS",
    "CityscapesFormatAdapter",
    "FoggyCityscapesAdapter",
    "boxes_from_instance_ids",
    "HOMEOBJECTS_CLASSES",
    "IMAGE_DECODING",
    "CocoAdapter",
    "DatasetAdapter",
    "HomeObjectsAdapter",
    "YoloFormatAdapter",
    "load_image",
]
