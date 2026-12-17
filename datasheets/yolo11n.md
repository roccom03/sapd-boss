# Datasheet: YOLO11n

| Campo | Valore |
|---|---|
| Nome | YOLO11n (Ultralytics), pesi pre-addestrati su COCO |
| Tipo | Modello di rilevamento a un passaggio; quarta rete proposta (decisione del 17/12, da confermare con Rocco) |
| Versione | File `yolo11n.pt` del rilascio Ultralytics; versione del pacchetto `ultralytics` fissata in `requirements.txt`, hash del file dei pesi nel README |
| Licenza | AGPL-3.0 (codice e pesi) |
| Link | https://docs.ultralytics.com/models/yolo11/ ; https://github.com/ultralytics/ultralytics |
| Dato dichiarato dalla fonte | 2,6M parametri, 39,5 mAP@[.5:.95] su COCO val2017 a 640 pixel (protocollo Ultralytics, non confrontabile con i nostri numeri) |
| Dati di addestramento | COCO train2017 |
| Uso nel banco | `UltralyticsDetector` (stesso adattatore di YOLOv8n) |
