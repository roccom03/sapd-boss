# Datasheet: SSDlite320 MobileNetV3-Large

| Campo | Valore |
|---|---|
| Nome | `ssdlite320_mobilenet_v3_large` (torchvision) |
| Tipo | Modello di rilevamento a un passaggio con convoluzioni separabili, ingresso fisso 320x320 |
| Versione | Pesi `SSDLite320_MobileNet_V3_Large_Weights.COCO_V1` (= `DEFAULT`); versione di torchvision fissata in `requirements.txt` |
| Licenza | BSD-3-Clause (torchvision); pesi addestrati su COCO |
| Link | https://docs.pytorch.org/vision/stable/models/generated/torchvision.models.detection.ssdlite320_mobilenet_v3_large.html |
| Citazione | Liu et al., ECCV 2016 (`liu2016ssd`); Sandler et al., CVPR 2018 (`sandler2018`); documentazione torchvision (`torchvision`) |
| Dato dichiarato dalla fonte | 21,3 box mAP su COCO val2017 (protocollo torchvision, non confrontabile con i nostri numeri) |
| Uso nel banco | `TorchvisionDetector` |
