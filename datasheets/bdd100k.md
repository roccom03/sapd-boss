# Datasheet: BDD100K

| Campo | Valore |
|---|---|
| Nome | BDD100K (Berkeley DeepDrive) |
| Tipo | Dataset di guida con meteo e ora del giorno annotati |
| Versione | Immagini 100K, etichette di rilevamento 2D (rilascio 2020); split `val` |
| Licenza | Dati ed etichette: uso educativo, di ricerca e non profit; uso commerciale riservato ai membri di BDD e BAIR Commons. Codice del toolkit: BSD 3-Clause |
| Link | https://bdd-data.berkeley.edu ; https://doc.bdd100k.com |
| Citazione | Yu et al., CVPR 2020 (`yu2020bdd`) |
| Formato annotazioni | JSON BDD100K (riquadri `box2d`, attributi `weather` e `timeofday`) |
| Uso nel banco | Esperimenti su condizioni reali, filtrati per meteo e ora (Rocco); `Bdd100kAdapter` |
| Dati personali | Scene stradali con persone e targhe; restano fuori dal repository |
