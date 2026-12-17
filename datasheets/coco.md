# Datasheet: COCO

| Campo | Valore |
|---|---|
| Nome | Microsoft COCO (Common Objects in Context) |
| Tipo | Dataset, base pulita da perturbare |
| Versione | 2017, split `val2017` (5000 immagini) |
| Licenza | Annotazioni CC BY 4.0; immagini soggette ai Flickr Terms of Use, il consorzio non ne detiene il copyright |
| Link | https://cocodataset.org (termini: https://cocodataset.org/#termsofuse) |
| Citazione | Lin et al., ECCV 2014 (`lin2014coco`) |
| Formato annotazioni | JSON COCO (riquadri `[x, y, w, h]`, 80 categorie usate su 91 definite) |
| Uso nel banco | Versioni perturbate con le sette perturbazioni a cinque intensità; `CocoAdapter` |
| Dati personali | Le immagini ritraggono persone; restano fuori dal repository (`data/` è ignorata da git) |
