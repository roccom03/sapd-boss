# Datasheet: ExDark

| Campo | Valore |
|---|---|
| Nome | ExDark (Exclusively Dark Image Dataset) |
| Tipo | Dataset di immagini a bassa luce (10 condizioni, dal buio al crepuscolo) |
| Versione | Rilascio del repository ufficiale (7363 immagini, 12 classi) |
| Licenza | ExDark Dataset Research Use Terms 1.0: solo ricerca accademica non commerciale (link e hash nel README della repo) |
| Link | https://github.com/cs-chan/Exclusively-Dark-Image-Dataset |
| Citazione | Loh e Chan, CVIU 2019 (`loh2019exdark`) |
| Formato annotazioni | Riquadri in stile PASCAL VOC (file di testo per immagine), 12 classi |
| Uso nel banco | Esperimenti su buio reale (Rocco); `ExDarkAdapter` |
| Sottoinsieme usato | Test della suddivisione del paper: 2563 immagini, 7117 riquadri, nessun filtro sul tipo di luce; i risultati si suddividono per tipo di luce (`imageclasslist.txt`) |
| Pulizia | Sul dataset intero l'adattatore usa 7362 immagini su 7363: 50 riquadri che escono dal bordo di al più 15 pixel sono tagliati al bordo, l'immagine `2015_05894` con l'annotazione vuota è scartata, il nome `2015_00391.JPG` con maiuscole diverse tra immagine e annotazione è gestito esplicitamente. Il test del paper non contiene nessuna di queste anomalie |
| Dati personali | Le immagini ritraggono persone; restano fuori dal repository |
