# Datasheet: HomeObjects-3K

| Campo | Valore |
|---|---|
| Nome | HomeObjects-3K (Ultralytics) |
| Tipo | Dataset, base pulita da perturbare (interni domestici) |
| Versione | 1.0.0; split `val` (403 immagini e 403 file di etichette nell'archivio scaricato, contati il 17/12) |
| Licenza | AGPL-3.0 |
| Link | https://docs.ultralytics.com/datasets/detect/homeobjects-3k/ |
| Citazione | Jocher e Rizwan, Ultralytics Datasets, 2025 (`homeobjects`) |
| Formato annotazioni | Ultralytics YOLO (`class cx cy w h`, normalizzati), 12 classi |
| Uso nel banco | Versioni perturbate; `HomeObjectsAdapter` |
| Sottoinsieme usato | Validazione: 403 immagini con 2200 riquadri, di cui 19 piccoli (area < 32²), 289 medi e 1892 grandi (area ≥ 96²), contati con `HomeObjectsAdapter` e le fasce COCO di `SIZE_RANGES` |
| Note | Nessuno split di test: si usa la validazione, verificando che le reti non siano state addestrate su di essa |
| Dati personali | Nessuno dichiarato; le immagini restano fuori dal repository |
