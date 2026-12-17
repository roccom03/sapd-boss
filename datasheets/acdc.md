# Datasheet: ACDC

| Campo | Valore |
|---|---|
| Nome | ACDC (Adverse Conditions Dataset with Correspondences) |
| Tipo | Dataset con condizioni avverse reali (nebbia, notte, pioggia, neve) |
| Versione | Versione estesa (arXiv:2104.13395, annotazioni di rilevamento in formato COCO); split `val`, perché le etichette di test non sono pubbliche |
| Licenza | Solo uso non commerciale (ricerca, didattica, pubblicazioni, sperimentazione personale), previa accettazione dei termini |
| Link | https://acdc.vision.ee.ethz.ch |
| Citazione | Sakaridis et al., ICCV 2021 (`sakaridis2021acdc`); versione estesa (`sakaridis2025acdcext`) |
| Formato annotazioni | Poligoni convertiti in formato COCO |
| Uso nel banco | Esperimenti su condizioni reali (Rocco); `AcdcAdapter` |
| Dati personali | Scene stradali con persone e targhe; restano fuori dal repository |
