# Datasheet: Foggy Cityscapes

| Campo | Valore |
|---|---|
| Nome | Foggy Cityscapes (nebbia sintetica su Cityscapes) |
| Tipo | Dataset con nebbia sintetica basata sulla profondità |
| Versione | Rilascio "Semantic Foggy Scene Understanding with Synthetic Data" (IJCV 2018); split `val` di Cityscapes |
| Licenza | Nessuna licenza propria dichiarata; le immagini si scaricano dal sito di Cityscapes, che ne ammette solo l'uso non commerciale previa accettazione dei termini |
| Link | https://people.ee.ethz.ch/~csakarid/SFSU_synthetic/ ; https://www.cityscapes-dataset.com |
| Citazione | Sakaridis et al., IJCV 2018 (`sakaridis2018foggy`); Cordts et al., CVPR 2016 (`cordts2016`) |
| Formato annotazioni | Ereditate da Cityscapes (poligoni di istanza da convertire in riquadri) |
| Uso nel banco | Esperimenti su condizioni reali/sintetiche di nebbia (Rocco); `FoggyCityscapesAdapter` |
| Sottoinsieme usato | Tutte le 500 immagini di validazione, con le tre densità di nebbia (beta 0.005, 0.01, 0.02); le 52 immagini "refined" al più come controllo a parte |
| Riferimento pulito | Le stesse 500 immagini di validazione senza nebbia, da `leftImg8bit_trainvaltest.zip` di Cityscapes (SHA-256 nel README), lette da `CityscapesAdapter` (dataset `cityscapes_val`) |
| Dati personali | Scene stradali con persone e targhe; restano fuori dal repository |
