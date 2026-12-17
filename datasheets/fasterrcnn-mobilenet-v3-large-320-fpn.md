# Datasheet: Faster R-CNN MobileNetV3-Large 320 FPN

| Campo | Valore |
|---|---|
| Nome | `fasterrcnn_mobilenet_v3_large_320_fpn` (torchvision) |
| Tipo | Modello di rilevamento a due stadi con backbone MobileNetV3-Large, ingresso a bassa risoluzione |
| Versione | Pesi `FasterRCNN_MobileNet_V3_Large_320_FPN_Weights.COCO_V1` (= `DEFAULT`); versione di torchvision fissata in `requirements.txt` |
| Licenza | BSD-3-Clause (torchvision); pesi addestrati su COCO |
| Link | https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.detection.fasterrcnn_mobilenet_v3_large_320_fpn.html |
| Citazione | Ren et al., NeurIPS 2015 (`ren2015`); documentazione torchvision (`torchvision`) |
| Dato dichiarato dalla fonte | 22,8 box mAP su COCO val2017 (protocollo torchvision, non confrontabile con i nostri numeri) |
| Uso nel banco | `TorchvisionDetector` |
