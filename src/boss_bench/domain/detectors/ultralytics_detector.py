"""Reti di rilevamento Ultralytics: YOLOv8n e YOLO11n (Adapter)."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np
import torch
import ultralytics
from ultralytics import YOLO

from boss_bench.data.class_map import ClassMap
from boss_bench.domain.detectors.base import (
    DEFAULT_SCORE_THRESHOLD,
    DetectorAdapter,
    check_weights,
)

#: Lato dell'immagine d'ingresso predefinito delle reti COCO di Ultralytics.
DEFAULT_IMGSZ = 640

#: Soglia IoU predefinita della NMS di Ultralytics in predizione.
DEFAULT_IOU = 0.7

#: Numero massimo di riquadri per immagine, predefinito di Ultralytics.
DEFAULT_MAX_DET = 300


class UltralyticsDetector(DetectorAdapter):
    """Adattatore per le reti YOLO di Ultralytics.

    Ultralytics interpreta gli array NumPy come immagini BGR (convenzione OpenCV): l'immagine
    RGB del banco viene quindi convertita in BGR prima della predizione. Ridimensionamento
    (letterbox) e NMS li fa Ultralytics, che riporta i riquadri alle dimensioni originali.

    Args:
        model: Modello Ultralytics già caricato.
        network: Nome della rete nei risultati, per esempio ``yolo11n``.
        network_version: Versione o file dei pesi.
        class_map: Tabella delle classi.
        class_source: Sorgente delle etichette nella tabella.
        score_threshold: Confidenza minima, passata anche a Ultralytics.
        device: Dispositivo PyTorch.
        imgsz: Lato dell'immagine d'ingresso.
        iou: Soglia IoU della NMS.
        max_det: Numero massimo di riquadri per immagine.

    Raises:
        ValueError: Se un parametro non è valido.
    """

    def __init__(
        self,
        model: YOLO,
        *,
        network: str,
        network_version: str,
        class_map: ClassMap,
        class_source: str = "coco",
        score_threshold: float = DEFAULT_SCORE_THRESHOLD,
        device: str = "cpu",
        imgsz: int = DEFAULT_IMGSZ,
        iou: float = DEFAULT_IOU,
        max_det: int = DEFAULT_MAX_DET,
    ) -> None:
        super().__init__(
            network=network,
            network_version=network_version,
            class_map=class_map,
            class_source=class_source,
            score_threshold=score_threshold,
            device=device,
        )
        if imgsz <= 0 or max_det <= 0:
            raise ValueError(f"imgsz e max_det devono essere positivi: {imgsz}, {max_det}")
        if not 0.0 <= iou <= 1.0:
            raise ValueError(f"iou fuori da [0, 1]: {iou}")
        self.model = model
        self.imgsz = imgsz
        self.iou = iou
        self.max_det = max_det

    @classmethod
    def from_file(
        cls,
        weights_path: str | Path,
        *,
        class_map: ClassMap,
        sha256: str | None = None,
        network: str | None = None,
        class_source: str = "coco",
        score_threshold: float = DEFAULT_SCORE_THRESHOLD,
        device: str = "cpu",
        imgsz: int = DEFAULT_IMGSZ,
        iou: float = DEFAULT_IOU,
        max_det: int = DEFAULT_MAX_DET,
    ) -> UltralyticsDetector:
        """Carica una rete Ultralytics da un file ``.pt`` locale.

        Args:
            weights_path: File dei pesi, per esempio ``weights/yolo11n.pt``.
            class_map: Tabella delle classi.
            sha256: Hash atteso del file; se dato, viene verificato (RNF1).
            network: Nome della rete nei risultati; predefinito il nome del file senza
                estensione.
            class_source: Sorgente delle etichette nella tabella.
            score_threshold: Confidenza minima.
            device: Dispositivo PyTorch.
            imgsz: Lato dell'immagine d'ingresso.
            iou: Soglia IoU della NMS.
            max_det: Numero massimo di riquadri per immagine.

        Returns:
            L'adattatore pronto all'uso.

        Raises:
            WeightsError: Se il file manca o ha un hash diverso.
        """
        path = check_weights(weights_path, sha256)
        return cls(
            YOLO(str(path), task="detect"),
            network=network or path.stem,
            network_version=path.name,
            class_map=class_map,
            class_source=class_source,
            score_threshold=score_threshold,
            device=device,
            imgsz=imgsz,
            iou=iou,
            max_det=max_det,
        )

    def _raw_predict(
        self, image: np.ndarray
    ) -> list[tuple[tuple[float, float, float, float], str, float]]:
        with self._stage("preprocess"):
            bgr = np.ascontiguousarray(image[..., ::-1])
        with self._stage("model"):
            results = self.model.predict(
                source=bgr,
                imgsz=self.imgsz,
                conf=self.score_threshold,
                iou=self.iou,
                max_det=self.max_det,
                device=self.device,
                verbose=False,
            )
        with self._stage("postprocess"):
            if len(results) != 1:
                raise RuntimeError(f"{self.network}: attesi i risultati di 1 immagine, ricevuti {len(results)}")
            boxes = results[0].boxes
            names = results[0].names
            result = []
            for box, index, score in zip(
                boxes.xyxy.cpu().tolist(), boxes.cls.cpu().tolist(), boxes.conf.cpu().tolist(), strict=True
            ):
                index = int(index)
                if index not in names:
                    raise IndexError(f"{self.network}: indice di classe {index} senza nome")
                result.append((tuple(box), names[index], float(score)))
        return result

    def _describe(self) -> dict[str, Any]:
        device = "CUDA" if str(self.device).startswith("cuda") else str(self.device).upper()
        return {
            "input_resolution": f"{self.imgsz} letterbox di Ultralytics (proporzioni mantenute)",
            "runtime": f"PyTorch {torch.__version__}, Ultralytics {ultralytics.__version__}, {device}",
            "preprocessing": "uint8 RGB -> BGR (convenzione Ultralytics per gli array NumPy)",
            "postprocessing": (
                f"NMS IoU {self.iou}, al massimo {self.max_det} riquadri; "
                f"soglia di confidenza {self.score_threshold}"
            ),
        }
