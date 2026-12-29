"""Reti di rilevamento di torchvision: Faster R-CNN e SSDlite (Adapter)."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

import numpy as np
import torch
import torchvision
from torchvision.models import detection

from boss_bench.data.class_map import ClassMap
from boss_bench.domain.detectors.base import (
    DEFAULT_SCORE_THRESHOLD,
    DetectorAdapter,
    check_weights,
)

#: Architetture supportate: costruttore e pesi COCO di riferimento (per i nomi delle classi).
ARCHITECTURES: dict[str, tuple[Callable[..., torch.nn.Module], Any]] = {
    "fasterrcnn_mobilenet_v3_large_320_fpn": (
        detection.fasterrcnn_mobilenet_v3_large_320_fpn,
        detection.FasterRCNN_MobileNet_V3_Large_320_FPN_Weights.COCO_V1,
    ),
    "ssdlite320_mobilenet_v3_large": (
        detection.ssdlite320_mobilenet_v3_large,
        detection.SSDLite320_MobileNet_V3_Large_Weights.COCO_V1,
    ),
}


def build_model(architecture: str) -> torch.nn.Module:
    """Costruisce l'architettura con 91 classi COCO e pesi casuali, senza scaricare nulla.

    Args:
        architecture: Una chiave di :data:`ARCHITECTURES`.

    Returns:
        Il modello, da riempire con :meth:`torch.nn.Module.load_state_dict`.

    Raises:
        ValueError: Se l'architettura non è supportata.
    """
    if architecture not in ARCHITECTURES:
        raise ValueError(
            f"architettura torchvision non supportata: {architecture!r}; "
            f"scegliere tra {sorted(ARCHITECTURES)}"
        )
    builder, reference = ARCHITECTURES[architecture]
    return builder(
        weights=None, weights_backbone=None, num_classes=len(reference.meta["categories"])
    )


def coco_categories(architecture: str) -> list[str]:
    """Nomi delle classi indicizzati come le uscite della rete (91 voci, con ``N/A``).

    Args:
        architecture: Una chiave di :data:`ARCHITECTURES`.

    Returns:
        Lista di nomi; l'indice 0 è ``__background__``.

    Raises:
        ValueError: Se l'architettura non è supportata.
    """
    if architecture not in ARCHITECTURES:
        raise ValueError(f"architettura torchvision non supportata: {architecture!r}")
    return list(ARCHITECTURES[architecture][1].meta["categories"])


class TorchvisionDetector(DetectorAdapter):
    """Adattatore per Faster R-CNN e SSDlite di torchvision.

    L'immagine ``uint8`` RGB diventa un tensore ``float`` in ``[0, 1]`` di forma
    ``(3, H, W)``; ridimensionamento e normalizzazione li fa la trasformazione interna della
    rete, che riporta i riquadri alle dimensioni originali.

    Args:
        model: Modello torchvision di rilevamento già caricato.
        architecture: Una chiave di :data:`ARCHITECTURES`.
        categories: Nomi delle classi indicizzati come le uscite della rete.
        network: Nome della rete nei risultati.
        network_version: Versione o file dei pesi.
        class_map: Tabella delle classi.
        class_source: Sorgente delle etichette nella tabella.
        score_threshold: Confidenza minima, applicata anche dentro la rete.
        device: Dispositivo PyTorch.

    Raises:
        ValueError: Se l'architettura non è supportata o i parametri non sono validi.
    """

    model: torch.nn.Module

    def __init__(
        self,
        model: torch.nn.Module,
        *,
        architecture: str,
        categories: Sequence[str],
        network: str,
        network_version: str,
        class_map: ClassMap,
        class_source: str = "coco",
        score_threshold: float = DEFAULT_SCORE_THRESHOLD,
        device: str = "cpu",
    ) -> None:
        super().__init__(
            network=network,
            network_version=network_version,
            class_map=class_map,
            class_source=class_source,
            score_threshold=score_threshold,
            device=device,
        )
        if architecture not in ARCHITECTURES:
            raise ValueError(f"architettura torchvision non supportata: {architecture!r}")
        self.architecture = architecture
        self.categories = list(categories)
        self.model = model.to(device).eval()
        self._set_internal_threshold(self.score_threshold)

    @classmethod
    def from_file(
        cls,
        architecture: str,
        weights_path: str | Path,
        *,
        class_map: ClassMap,
        sha256: str | None = None,
        network: str | None = None,
        class_source: str = "coco",
        score_threshold: float = DEFAULT_SCORE_THRESHOLD,
        device: str = "cpu",
    ) -> TorchvisionDetector:
        """Costruisce la rete e carica i pesi da un file locale.

        Args:
            architecture: Una chiave di :data:`ARCHITECTURES`.
            weights_path: File ``.pth`` con lo ``state_dict`` COCO.
            class_map: Tabella delle classi.
            sha256: Hash atteso del file; se dato, viene verificato (RNF1).
            network: Nome della rete nei risultati; predefinito il nome dell'architettura.
            class_source: Sorgente delle etichette nella tabella.
            score_threshold: Confidenza minima.
            device: Dispositivo PyTorch.

        Returns:
            L'adattatore pronto all'uso.

        Raises:
            WeightsError: Se il file manca o ha un hash diverso.
            RuntimeError: Se i pesi non corrispondono all'architettura.
        """
        path = check_weights(weights_path, sha256)
        model = build_model(architecture)
        state = torch.load(path, map_location="cpu", weights_only=True)
        model.load_state_dict(state)
        return cls(
            model,
            architecture=architecture,
            categories=coco_categories(architecture),
            network=network or architecture,
            network_version=path.name,
            class_map=class_map,
            class_source=class_source,
            score_threshold=score_threshold,
            device=device,
        )

    def _set_internal_threshold(self, threshold: float) -> None:
        if hasattr(self.model, "roi_heads"):  # Faster R-CNN
            self.model.roi_heads.score_thresh = threshold
        elif hasattr(self.model, "score_thresh"):  # SSD
            self.model.score_thresh = threshold
        else:
            raise ValueError(f"modello senza soglia di confidenza nota: {type(self.model).__name__}")

    def _raw_predict(
        self, image: np.ndarray
    ) -> list[tuple[tuple[float, float, float, float], str, float]]:
        with self._stage("preprocess"):
            # Copia: torch non accetta array in sola lettura (per esempio letti con PIL).
            tensor = torch.from_numpy(np.array(image, copy=True)).permute(2, 0, 1)
            tensor = tensor.to(self.device, dtype=torch.float32).div_(255.0)
        with self._stage("model"), torch.inference_mode():
            output = self.model([tensor])[0]
        with self._stage("postprocess"):
            boxes = output["boxes"].cpu().tolist()
            labels = output["labels"].cpu().tolist()
            scores = output["scores"].cpu().tolist()
            result = []
            for box, index, score in zip(boxes, labels, scores, strict=True):
                if not 0 <= index < len(self.categories):
                    raise IndexError(
                        f"{self.network}: indice di classe {index} fuori dalle "
                        f"{len(self.categories)} categorie"
                    )
                result.append((tuple(box), self.categories[index], float(score)))
        return result

    def _describe(self) -> dict[str, Any]:
        transform = self.model.transform
        if getattr(transform, "fixed_size", None):
            height, width = transform.fixed_size
            resolution = f"{width}x{height} ridimensionata senza mantenere le proporzioni"
        else:
            resolution = (
                f"lato corto {list(transform.min_size)}, lato lungo al massimo "
                f"{transform.max_size}, proporzioni mantenute"
            )
        if hasattr(self.model, "roi_heads"):
            heads = self.model.roi_heads
            post = f"NMS IoU {heads.nms_thresh}, al massimo {heads.detections_per_img} riquadri"
        else:
            post = (
                f"NMS IoU {self.model.nms_thresh}, al massimo {self.model.detections_per_img} "
                f"riquadri, {self.model.topk_candidates} candidati per livello"
            )
        device = "CUDA" if str(self.device).startswith("cuda") else str(self.device).upper()
        return {
            "architecture": self.architecture,
            "input_resolution": resolution,
            "runtime": f"PyTorch {torch.__version__}, torchvision {torchvision.__version__}, {device}",
            "preprocessing": (
                "uint8 RGB -> float32 [0, 1] (3, H, W); normalizzazione "
                f"media {list(transform.image_mean)} e deviazione {list(transform.image_std)}"
            ),
            "postprocessing": f"{post}; soglia di confidenza {self.score_threshold}",
        }
