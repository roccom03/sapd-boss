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
| Sottoinsieme usato | Le prime 500 immagini di `val2017` in ordine di `id` (`max_images: 500` nella configurazione dell'esperimento), uguali per tutte le reti e tutte le condizioni. Il sottoinsieme serve a far stare la serie perturbata nei tempi: con val2017 completo e 36 condizioni servirebbero circa 34 ore di sole reti su CPU |
| Pulizia | 36.781 annotazioni in `val2017`, di cui 446 `iscrowd` scartate di default: restano 36.335 riquadri. Le 48 immagini senza annotazioni restano, con verità di riferimento vuota, come nella valutazione COCO ufficiale |
| Dati personali | Le immagini ritraggono persone; restano fuori dal repository (`data/` è ignorata da git) |
