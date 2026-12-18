# Datasheet: ACDC

| Campo | Valore |
|---|---|
| Nome | ACDC (Adverse Conditions Dataset with Correspondences) |
| Tipo | Dataset con condizioni avverse reali (nebbia, notte, pioggia, neve) e, per ogni immagine, un riferimento dello stesso luogo con buona luce e cielo sereno |
| Versione | Versione estesa (arXiv:2104.13395) con le annotazioni di rilevamento; file `rgb_anon_trainvaltest.zip`, `gt_detection_trainval.zip`, `gt_detection_trainval_ref.zip` (SHA-256 nel README); split `val`, perché le etichette di test non sono pubbliche |
| Licenza | End User License Agreement di ETH Zurich (`License.pdf` negli zip): solo uso non commerciale (ricerca, didattica, pubblicazioni, sperimentazione personale); citazione obbligatoria; vietato condividere o distribuire il dataset o sue versioni modificate, ammesse le rappresentazioni astratte da cui non si ricostruiscono i dati (come le metriche); vietati usi militari o che mettano a rischio vite o beni |
| Link | https://acdc.vision.ee.ethz.ch (download dopo registrazione) |
| Citazione | Sakaridis et al., ICCV 2021 (`sakaridis2021acdc`); versione estesa (`sakaridis2025acdcext`) |
| Formato annotazioni | Formato COCO già fornito dagli autori: un file per condizione per le immagini avverse, un file unico per i riferimenti; le 8 classi con istanze di Cityscapes (tabella `cityscapes`, il ciclista diventa persona) |
| Uso nel banco | Esperimento `acdc_coppie` (Rocco); `AcdcAdapter`, dataset `acdc_<condizione>_val` e `acdc_<condizione>_val_ref` |
| Sottoinsieme usato | Validazione: 406 immagini avverse (100 nebbia, 106 notte, 100 pioggia, 100 neve); i riferimenti sono annotati solo per metà, quindi si usano le 203 coppie con entrambe le versioni annotate (50 nebbia, 53 notte, 50 pioggia, 50 neve) |
| Annotazioni scartate | Quelle `iscrowd` (gruppi non separabili), come per COCO |
| Dati personali | Si usano le immagini anonimizzate (`rgb_anon`), le sole distribuite senza richiesta; restano comunque fuori dal repository |
