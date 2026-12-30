# BOSS bench

Banco di prova riproducibile che misura quanto peggiorano le reti di rilevamento di oggetti con pioggia, nebbia, buio, controluce, sfocatura, rumore e compressione JPEG. Progetto del corso SAPD, gruppo 11.

Il banco confronta quattro reti (Faster R-CNN e SSDlite di torchvision, YOLOv8n e YOLO11n di Ultralytics) su dataset puliti a cui si applicano perturbazioni sintetiche (COCO, HomeObjects-3K) e su dataset raccolti in condizioni reali avverse (ACDC, Foggy Cityscapes, BDD100K, ExDark). Tutti i risultati sono scritti nel formato comune `boss.perception/0.1` (JSON Lines, UTF-8), definito e validato in `src/boss_bench/schema/`.

> Stato: completo per la consegna finale del 31/12/2026. Sono pronti:
> - il formato `boss.perception/0.1` (classi, lettura, scrittura, validazione);
> - la tabella delle classi;
> - le quattro reti di rilevamento;
> - gli adattatori di COCO, HomeObjects-3K, ACDC, Cityscapes, Foggy Cityscapes, BDD100K ed ExDark;
> - le perturbazioni e le metriche;
> - il livello applicativo con i comandi `boss-bench run`, `reproduce` e `report`;
> - il report in Markdown e LaTeX e gli intervalli di confidenza bootstrap (`scripts/intervalli.py`);
> - la misura dell'effetto delle regioni folla (`scripts/regioni_folla.py`);
> - i risultati della serie completa del 18/12 (`results/`, file completi nella release);
> - la misura del costo delle reti, tempo per stadio e memoria di picco (`results/costi/`).
>
> Il 19/12 un clone pulito su Linux, installato con i comandi qui sotto, ha passato i test, ha rieseguito la demo con file identici a quelli della copia di lavoro e ha rigenerato da `results/` report e tabelle della relazione, identici byte per byte. Il 20/12 la stessa prova su Windows 11 ha dato report e tabelle identici byte per byte; nella demo rieseguita mAP@.50 e quota di mancati sono identiche e la mAP@.50 sui soli oggetti grandi differisce al più di 0,0003 (RNF7, capitolo Validazione della relazione). Il 29-30/12 `boss-bench reproduce` ha rieseguito tutto il piano (132 esecuzioni) in un clone pulito di `main`, in 9 h 37 min su CPU: 127 esecuzioni sono identiche e nelle altre 5, tutte di Faster R-CNN, cambiano 65 record su 215.180, i punteggi al più di 9,7·10⁻⁶ in termini relativi, per il numero di thread di PyTorch; nessuna mAP cambia (`results/riproduzione_completa.json`).

## Struttura

| Cartella | Contenuto |
|---|---|
| `src/boss_bench/` | Il codice: livelli applicativo, dominio, dati, uscita, più `schema/` |
| `tests/` | Test unitari (`unit/`) e di integrazione (`integration/`) |
| `configs/` | Configurazioni degli esperimenti e tabelle delle classi |
| `datasheets/` | Schede di dataset e modelli (nome, versione, licenza, link) |
| `results/` | Risultati degli esperimenti: ogni numero riportato viene da qui |
| `scripts/` | Script di supporto |
| `docs/` | Relazione LaTeX (`latex/`), documentazione del codice (`api/`), consegne |
| `data/`, `weights/` | Dataset e pesi, **fuori da git** (vedi sotto) |

## Installazione

Serve **Python 3.14** (verificato con 3.14.7 su Linux). Le versioni esatte di tutte le dipendenze sono in `requirements.txt`; `pyproject.toml` dichiara i limiti inferiori.

```bash
git clone https://github.com/roccom03/sapd-boss.git
cd sapd-boss
python3.14 -m venv .venv
source .venv/bin/activate
```

**Con GPU NVIDIA** (PyTorch con CUDA da PyPI):

```bash
pip install -r requirements.txt
pip install -e . --no-deps
```

**Solo CPU** (PyTorch senza CUDA, molto più leggero):

```bash
pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu
pip install -e . --no-deps
```

Con [uv](https://docs.astral.sh/uv/) gli stessi comandi diventano `uv pip install ...`. Per la versione solo CPU serve anche `--index-strategy unsafe-best-match`: senza, uv cerca ogni pacchetto solo nel primo indice che lo contiene, e sull'indice di PyTorch non trova le versioni fissate di alcune dipendenze (per esempio `certifi`):

```bash
uv pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu --index-strategy unsafe-best-match
uv pip install -e . --no-deps
```

## Test

```bash
pytest
```

Con pesi e dataset presenti passano tutti i 497 test. Senza, 14 test che li richiedono vengono saltati con un messaggio che dice cosa manca (483 passati e 14 saltati). Su Windows e macOS se ne salta uno in più, `test_exdark_nomi_diversi_solo_per_maiuscole`, perché il file system non distingue le maiuscole (482 passati e 15 saltati).

I test vanno eseguiti in un clone Git: ogni esecuzione registra il commit del codice (RNF6), e senza `.git` sette test e `boss-bench run` si fermano con `git rev-parse HEAD fallito`. Per il codice estratto da `Codice.zip` della consegna basta `git init && git add -A && git -c user.name=boss -c user.email=boss@example.invalid commit -m codice` prima dei test, oppure clonare il repository.

## Documentazione del codice

La documentazione dell'API si genera con Sphinx dalle docstring (stile Google):

```bash
cd docs/api && make html
```

Le pagine finiscono in `docs/api/_build/html/index.html`.

## Eseguire un esperimento

Un esperimento si descrive in un file YAML in `configs/experiments/`: reti, dataset, perturbazioni con le intensità, metriche e seme. Con `measure_cost: true` misura anche il costo delle reti (sezione [Costo delle reti](#costo-delle-reti)). Reti e dataset si indicano per nome, come sono definiti in `configs/weights.yaml` e `configs/datasets.yaml`. Il formato completo è descritto in `src/boss_bench/application/config.py`.

```bash
boss-bench run configs/experiments/esempio_exdark.yaml   # oppure: python -m boss_bench run ...
```

Il comando esegue ogni coppia di rete e dataset, prima sulle immagini pulite e poi in ogni condizione perturbata. Per ogni coppia scrive i risultati in `<output_dir>/<rete>__<dataset>.jsonl` nel formato `boss.perception/0.1`, validato a ogni record, e aggiunge una riga al registro delle esecuzioni con:

- l'hash della configurazione;
- il seme;
- il commit Git (con `-dirty` se `src/`, `configs/`, `pyproject.toml` o `requirements.txt` hanno modifiche non registrate o file nuovi non ancora aggiunti a Git);
- le versioni delle librerie;
- il protocollo della rete: pre e post-elaborazione, soglia di confidenza, dispositivo. Le prime 132 righe di `results/run_log.jsonl` sono state scritte prima che il registro lo includesse e non lo contengono.

Il registro è `results/run_log.jsonl` se `output_dir` è una serie di `configs/riproduzione.yaml`, lo stesso che scrive `boss-bench reproduce` e che leggono `boss-bench report` e gli script dei risultati; per gli altri file, come l'esempio, è `<output_dir>/run_log.jsonl`. Un `--log` diverso per una serie del piano è un errore: i risultati cambierebbero mentre il registro del piano conserva il commit dell'esecuzione precedente. Il file YAML e `--log` si leggono a partire da `--root`, che per impostazione predefinita è la cartella corrente. Un errore interrompe l'esecuzione con un messaggio esplicito. L'esempio usa YOLOv8n e Faster R-CNN su 5 immagini di ExDark: servono i pesi in `weights/` e ExDark in `data/exdark/`.

## Riprodurre il report

Tutti i numeri del report si rigenerano con un solo comando (RNF7):

```bash
boss-bench reproduce            # usa configs/riproduzione.yaml
```

Il comando esegue, nell'ordine:

1. scarica in `weights/` i pesi mancanti e verifica l'hash SHA-256 di tutti;
2. legge gli esperimenti elencati in `configs/riproduzione.yaml` e controlla che reti e dataset siano definiti;
3. apre ogni dataset usato e ne legge la prima immagine, così un dato mancante emerge prima delle ore di calcolo;
4. crea una volta ogni metrica e ogni catena di perturbazioni richiesta, così un nome sbagliato nel YAML ferma tutto subito;
5. esegue gli esperimenti e registra ogni esecuzione in `results/run_log.jsonl`;
6. genera il report in `results/report/`.

Ogni `output_dir` degli esperimenti deve stare dentro `results/`, perché ogni numero del report deve venire da un file lì (RNF6). Un errore in qualunque passo interrompe il comando con un messaggio esplicito.

Per confrontare una riproduzione completa, fatta in un'altra copia del repository, con i risultati consegnati, record per record:

```bash
python scripts/confronta_riproduzione.py --riproduzione ../altra-copia --uscita results/riproduzione_completa.json
```

I file completi servono in entrambe le copie; dove mancano, il confronto usa i `*.metriche.jsonl`.

Opzioni utili:

- `--max-images N`: prova ridotta, con le prime N immagini di ogni dataset. Risultati e registro vanno in `results/prova-N/`, che git ignora, così non si mescolano con quelli veri. Con N piccolo una metrica può non essere definita, per esempio il richiamo sugli oggetti piccoli se le prime immagini non ne hanno, e il comando si ferma con un messaggio esplicito: con `--max-images 50` il piano attuale gira.
- `--device cuda`: esegue tutte le reti sulla GPU.
- `--skip-report`: si ferma dopo gli esperimenti.

Il piano contiene i dataset reali (`configs/experiments/reali.yaml`, quattro reti su sette dataset), Cityscapes senza nebbia come riferimento di Foggy Cityscapes (`cityscapes_riferimento.yaml`), ExDark diviso per i dieci tipi di illuminazione (`exdark_luce.yaml`, senza richiamo per dimensione perché in alcuni tipi mancano gli oggetti piccoli), BDD100K con un fattore alla volta rispetto al riferimento di giorno sereno (`bdd100k_fattori.yaml`), ACDC a coppie avversa-riferimento (`acdc_coppie.yaml`), HomeObjects-3K con le sette perturbazioni alle cinque intensità e con tre combinazioni a intensità 3, pioggia, nebbia e rumore con il buio (`homeobjects_perturbate.yaml`, `homeobjects_combinate.yaml`) e COCO val2017, prime 500 immagini per id, con le sette perturbazioni alle cinque intensità (`coco_perturbate.yaml`). Ogni esperimento calcola mAP@.50, mAP@[.5:.95], AP@.50 e quota di mancati sugli oggetti grandi ed ECE; tutti tranne ExDark diviso per illuminazione (`exdark_luce.yaml`) anche il richiamo per dimensione.

Per una prova veloce, per esempio nel video demo, c'è un piano ridotto: YOLOv8n sulle prime 20 immagini di HomeObjects-3K, pulito e con nebbia e buio alle intensità 1, 3 e 5. Su CPU dura un paio di minuti e scrive risultati e report in `results/demo/`, che git ignora:

```bash
boss-bench reproduce configs/demo/riproduzione.yaml
```

Il report da solo, senza rieseguire gli esperimenti, si rigenera dai file in `results/` con `boss-bench report` (stesso piano, predefinito `configs/riproduzione.yaml`). Il comando usa solo le esecuzioni del registro che appartengono agli esperimenti del piano: un `boss-bench run` di prova che ha scritto nello stesso registro resta fuori. Le tabelle della relazione si rigenerano dai file in `results/` con due script, che scrivono in `docs/latex/tabelle/`:

```bash
python scripts/tabelle_conclusioni.py --root .   # capitolo Conclusioni
python scripts/tabelle_validazione.py --root .   # capitolo Validazione, dagli intervalli
python scripts/tabella_costi.py --root .         # capitolo Validazione, costo delle reti
```

Il numero di parametri delle reti citato nella relazione viene da `scripts/conta_parametri_reti.py`, che lo riscrive in `results/parametri_reti.json` (con `--uscita` scrive altrove).

Le metriche considerano solo le classi che il dataset annota: una persona trovata in HomeObjects-3K, che non annota persone, resta nel file dei rilevamenti ma non conta come falso positivo.

### Risultati nel repository

I file completi di un esperimento contengono tutti i rilevamenti e su BDD100K di notte superano i 100 MB, il limite di GitHub: git li ignora. Una serie si esegue con `boss-bench reproduce` oppure con `boss-bench run`: in entrambi i casi finisce in `results/run_log.jsonl`, il registro che leggono gli script qui sotto. Dopo la serie si esegue

```bash
python scripts/estrai_metriche.py --archivio ../sapd-boss-risultati
```

che, per ogni esecuzione del registro, valida il file completo, scrive accanto `<nome>.metriche.jsonl` con i soli record `run` e `metric` (anch'esso validato) e copia il file completo, compresso con gzip, nella cartella d'archivio fuori dal repository. In git vanno i `*.metriche.jsonl`, `run_log.jsonl` e `results/archivio.json`, che riporta SHA-256, dimensione e numero di record di ogni file completo: chi rigenera i risultati può confrontarli con l'hash.

I file completi delle serie sono allegati, un tar per serie (tranne BDD100K ed ExDark, vedi sotto), alla release [`risultati-2026-12-18`](https://github.com/roccom03/sapd-boss/releases/tag/risultati-2026-12-18) del repository, pubblica. Le istruzioni per scaricarli e verificarne gli SHA-256 sono nella descrizione della release. Per ACDC (`acdc_coppie`), Cityscapes e Foggy Cityscapes (`cityscapes_riferimento`, `reali`) i file contengono solo nomi delle immagini, riquadri predetti e metriche, niente immagini né annotazioni: sono derivati astratti, per uso non commerciale; per ACDC lo permette in modo esplicito il punto 2.3 della licenza, con la citazione del dataset chiesta dal punto 2.2 (Sakaridis, Dai, Van Gool, ICCV 2021). Le predizioni immagine per immagine di BDD100K ed ExDark (72 esecuzioni) non sono allegate: le loro licenze limitano i dati alla ricerca non commerciale e non abbiamo potuto verificare che permettano di pubblicarle; le loro metriche e i loro intervalli sono in `results/`, e chi ha i dataset rigenera i file completi con `boss-bench run`, per esempio `boss-bench run configs/experiments/bdd100k_fattori.yaml`: l'esecuzione si registra in `results/run_log.jsonl`, come per `boss-bench reproduce`.

### Intervalli di confidenza

Gli intervalli al 95% (bootstrap percentile sulle immagini, 1000 ricampionamenti, seme 0) si calcolano dai file completi, rileggendo le annotazioni con gli adattatori: servono quindi i dataset in `data/`.

```bash
python scripts/intervalli.py --root . [--serie acdc_coppie ...] [--archivio ../sapd-boss-risultati]
```

Per ogni esecuzione lo script scrive l'intervallo di mAP@.50, mAP@.50 sugli oggetti grandi e quota di oggetti grandi mancati in ogni condizione. Scrive anche il peggioramento appaiato dal riferimento pulito. I confronti tra dataset sono in `configs/intervalli.yaml`: appaiati per Cityscapes e Foggy Cityscapes e per le coppie di ACDC, indipendenti per i sottoinsiemi di BDD100K. I risultati vanno in `results/intervalli/`. I confronti tra due serie (Cityscapes e Foggy Cityscapes) richiedono di passare le due serie insieme a `--serie`. Con `--serie` i confronti vanno in `confronti_<serie>.jsonl`.

In `results/intervalli/` ci sono gli intervalli della serie rifatta il 18/12 per ACDC, Cityscapes e Foggy Cityscapes, BDD100K, ExDark, HomeObjects-3K perturbata, COCO perturbata e le combinazioni su HomeObjects-3K: tutte le serie del piano. Ogni riga riporta anche la dimensione del campione (`campione`: immagini e, per la quota di mancati, oggetti grandi). COCO perturbata è la più lenta (80 classi, 36 condizioni per rete): circa 2 ore e mezza per rete su CPU; le reti si possono eseguire in parallelo passando a ogni processo un registro con la sola esecuzione di quella rete (`--registro`), perché ogni intervallo riparte dallo stesso seme.

### Regioni folla

Cityscapes (e Foggy Cityscapes), ACDC e COCO annotano alcuni gruppi di oggetti come un'unica regione (`cargroup`, `iscrowd`). Il formato `boss.perception/0.1` non ha un campo per queste regioni, quindi il banco le scarta e un rilevamento che ci cade dentro conta come falso positivo, mentre `COCOeval` lo ignora. Lo script misura quanto cambia:

```bash
python scripts/regioni_folla.py --root . --archivio ../sapd-boss-risultati
```

Per ogni esecuzione su un dataset con regioni folla e per ogni condizione calcola con `pycocotools` la mAP@.50 come il banco (e controlla che coincida con quella del bootstrap) e con le regioni folla ignorate. Scrive anche i cali appaiati nei due modi e una riga finale con gli scarti massimi, in `results/regioni_folla.jsonl`. Servono i dataset in `data/`; su un portatile ci sono voluti 11 minuti su CPU. Esito: la mAP@.50 cresce al più di 0,0104, i cali di Foggy Cityscapes e di COCO cambiano al più di 0,3 punti, la quota di oggetti grandi mancati non può cambiare, perché dipende solo dagli oggetti annotati (capitolo Validazione della relazione).

### Costo delle reti

Con `measure_cost: true` nel file YAML ogni rete gira in un processo nuovo e ogni predizione registra nel campo `latency_ms` i millisecondi di tre stadi, uguali per tutte le reti:

- `preprocess`: la conversione dell'immagine fatta dal banco;
- `model`: la chiamata alla libreria della rete, con il ridimensionamento e la NMS che la libreria fa al suo interno;
- `postprocess`: la lettura dell'uscita, la soglia e la conversione delle classi.

Le misure partono dopo le inferenze di riscaldamento e la perturbazione resta fuori. Ogni condizione riceve la mediana di ogni stadio e il 95° percentile del totale; l'esecuzione riceve la memoria residente di picco del processo e i thread di PyTorch usati. Il record `run` aggiunge al `runtime` il processore e i thread, perché i tempi valgono solo per la macchina che li ha misurati. `threads: N` fissa i thread di PyTorch dopo il riscaldamento: senza, Ultralytics li porta a `min(8, CPU - 1)` e le reti di torchvision ne usano un altro numero. Se cambiano durante le misure, l'esecuzione si ferma con un errore.

La serie del piano è `configs/experiments/costi.yaml`: le quattro reti sulle 500 immagini pulite di COCO, 4 thread, risultati in `results/costi/`. Va eseguita con la macchina scarica, perché un altro processo falsa i tempi:

```bash
boss-bench run configs/experiments/costi.yaml
```

## Dataset e pesi

Dataset e pesi sono troppo grandi per git: vanno in `data/` e `weights/`, che il repository ignora.

### Pesi delle reti

Link e hash SHA-256 sono in `configs/weights.yaml`. Questo comando scarica i file mancanti in `weights/` e verifica l'hash di tutti; se un hash non coincide si ferma con un errore:

```bash
python scripts/scarica_pesi.py
```

| Rete | File | Link | SHA-256 |
|---|---|---|---|
| Faster R-CNN MobileNetV3-Large 320 FPN (torchvision) | `fasterrcnn_mobilenet_v3_large_320_fpn-907ea3f9.pth` | [download.pytorch.org](https://download.pytorch.org/models/fasterrcnn_mobilenet_v3_large_320_fpn-907ea3f9.pth) | `907ea3f91ff92242bc1baea8049276a3e76bca48ce7560bd268cc029f37977b5` |
| SSDlite320 MobileNetV3-Large (torchvision) | `ssdlite320_mobilenet_v3_large_coco-a79551df.pth` | [download.pytorch.org](https://download.pytorch.org/models/ssdlite320_mobilenet_v3_large_coco-a79551df.pth) | `a79551df90c79834bcd3bb3845ef9d966b5449a3a9b2833ae8404778ca5d65d2` |
| YOLOv8n (Ultralytics) | `yolov8n.pt` | [GitHub ultralytics/assets v8.4.0](https://github.com/ultralytics/assets/releases/download/v8.4.0/yolov8n.pt) | `f59b3d833e2ff32e194b5bb8e08d211dc7c5bdf144b90d2c8412c47ccfc83b36` |
| YOLO11n (Ultralytics) | `yolo11n.pt` | [GitHub ultralytics/assets v8.4.0](https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11n.pt) | `0ebbc80d4a7680d14987a577cd21342b65ecfd94632bd9a8da63ae6417644ee1` |

### Dataset

| Dataset | Link | SHA-256 |
|---|---|---|
| COCO: annotazioni `annotations_trainval2017.zip` (da estrarre `annotations/instances_val2017.json` in `data/coco/`) | [cocodataset.org](http://images.cocodataset.org/annotations/annotations_trainval2017.zip) | `113a836d90195ee1f884e704da6304dfaaecff1f023f49b6ca93c4aaae470268` |
| COCO: immagini `val2017.zip` (da estrarre in `data/coco/`, cartella `val2017/`) | [cocodataset.org](http://images.cocodataset.org/zips/val2017.zip) | `4f7e2ccb2866ec5041993c9cf2a952bbed69647b115d0f74da7ce8f4bef82f05` |
| HomeObjects-3K (archivio `homeobjects-3K.zip`, da estrarre in `data/homeobjects-3K/`) | [GitHub ultralytics/assets v0.0.0](https://github.com/ultralytics/assets/releases/download/v0.0.0/homeobjects-3K.zip) | `0f7862ed6bd3fe6aba62748069b2ae268d94066a4891532aa5fda3c9b82f4613` |
| ACDC: annotazioni `gt_detection_trainval.zip` (da estrarre `gt_detection/` in `data/acdc/`) | [acdc.vision.ee.ethz.ch/download](https://acdc.vision.ee.ethz.ch/download) (serve un account) | `9e9b3157c3e9d1de5bcf492ccbca0e736f888082042f5df051806b9465643e97` |
| ACDC: annotazioni dei riferimenti `gt_detection_trainval_ref.zip` (da estrarre `gt_detection/` in `data/acdc/`) | [acdc.vision.ee.ethz.ch/download](https://acdc.vision.ee.ethz.ch/download) (serve un account) | `76d3e66c01b92e24bcaa29db861f0b638215a6afcd7229dc6394dcbc9d0f9781` |
| ACDC: immagini anonimizzate `rgb_anon_trainvaltest.zip`, 15,6 GB (da estrarre `rgb_anon/*/val/` e `rgb_anon/*/val_ref/` in `data/acdc/`) | [acdc.vision.ee.ethz.ch/download](https://acdc.vision.ee.ethz.ch/download) (serve un account) | `f1765e65f077b5f33f9b58fe05b802bdecf24c798f8f95e7d217c223e5bb56d3` |
| Foggy Cityscapes: annotazioni `gtFine_trainvaltest.zip` (da estrarre `gtFine/val/` in `data/cityscapes/`) | [Cityscapes, pacchetto 1](https://www.cityscapes-dataset.com/file-handling/?packageID=1) (serve un account) | `40461a50097844f400fef147ecaf58b18fd99e14e4917fb7c3bf9c0d87d95884` |
| Foggy Cityscapes: immagini `leftImg8bit_trainvaltest_foggy.zip` (da estrarre `leftImg8bit_foggy/val/` in `data/cityscapes/`) | [Cityscapes, pacchetto 29](https://www.cityscapes-dataset.com/file-handling/?packageID=29) (serve un account) | `08394f585ebe14017f05a7be93e9a237be868b544abf719a692aefae9383b2a1` |
| Cityscapes senza nebbia (riferimento di Foggy Cityscapes): immagini `leftImg8bit_trainvaltest.zip`, 11,6 GB (da estrarre `leftImg8bit/val/` in `data/cityscapes/`) | [Cityscapes, pagina dei download](https://www.cityscapes-dataset.com/downloads/) (serve un account) | `3ccff9ac1fa1d80a6a064407e589d747ed0657aac7dc495a4403ae1235a37525` |
| BDD100K: etichette `bdd100k_labels.zip` (2018; da estrarre `100k/val/` in `data/bdd100k/labels/`) | [server BDD100K](http://128.32.162.150/bdd100k/bdd100k_labels.zip), dal portale http://bdd-data.berkeley.edu/ (serve un account) | `7f1f9043c70a6ff0788a323cfb914aeced109a37b7150740d670a347c881394a` |
| BDD100K: immagini `bdd100k_images_100k.zip` (da estrarre `100k/val/` in `data/bdd100k/images/`) | [server BDD100K](http://128.32.162.150/bdd100k/bdd100k_images_100k.zip) | `afd149eadb49657ef5ad7bb6e9d77cc8b7927a576ee2b475b720028274e02784` |
| ExDark: immagini `ExDark.zip` (da estrarre in `data/exdark/` senza `__MACOSX/`, cartella `ExDark/`) | [Google Drive](https://drive.google.com/file/d/1BHmPgu8EsHoFDDkMGLVoXIlCth2dW6Yx/view), dal [repository ufficiale](https://github.com/cs-chan/Exclusively-Dark-Image-Dataset) | `2d21a1edc004603ef36635e08c5e5aa5b4f41b95863b083883f41ad1dd116779` |
| ExDark: annotazioni `ExDark_groundtruth.zip` (da estrarre in `data/exdark/` senza `__MACOSX/`, cartella `ExDark_Annno/`) | [Google Drive](https://drive.google.com/file/d/1P3iO3UYn7KoBi5jiUkogJq96N6maZS1i/view) | `37e535b71d2e43942f6dbaad1925dd325aff9873b83b498f823f20c375b7d35d` |
| ExDark: suddivisioni e illuminazione `imageclasslist.txt` (in `data/exdark/`) | [GitHub, commit 8709ac6](https://raw.githubusercontent.com/cs-chan/Exclusively-Dark-Image-Dataset/8709ac68e386a70067903e932c3e8450a5eb2060/Groundtruth/imageclasslist.txt) | `57eb0a9a7f567f6edbff14d6bb7b65106c55edcde51c02515d4a43f83945a1ad` |

L'archivio di HomeObjects-3K non ha una cartella in cima: va estratto dentro una cartella nuova, per esempio con

```bash
unzip homeobjects-3K.zip -d data/homeobjects-3K
```

Le schede complete (versione, licenza, link) sono in `datasheets/`, una per dataset e una per rete.

Per BDD100K il file `bdd100k_det_20_labels.zip` del server contiene 2000 immagini e nessuna etichetta (verificato il 17/12/2026): il banco usa le etichette del 2018 in `bdd100k_labels.zip`.

## Consegna finale

`scripts/prepara_consegna.py` costruisce lo zip per Teams, `11_Final-Submission_<Portavoce>_BOSS.zip`, con relazione, presentazione, video demo, il codice del commit indicato (`git archive`, quindi senza dati né pesi) e `Repository.txt` con link e commit. Si ferma se manca un file o se ci sono modifiche non salvate:

```bash
python scripts/prepara_consegna.py --relazione docs/latex/_build/main.pdf \
    --presentazione ../slide/BOSS_bench_presentazione.pptx --video ../video/demo.mp4 --portavoce Mitola
```

## Licenze

- **Codice del progetto**: GNU Affero General Public License v3.0 (AGPL-3.0), testo completo in [`LICENSE`](LICENSE). È la licenza di Ultralytics, di cui il banco usa YOLOv8n e YOLO11n, e di HomeObjects-3K: con un'altra licenza il programma distribuito nel suo insieme resterebbe comunque soggetto all'AGPL. Chi modifica il banco e lo mette a disposizione di altri, anche come servizio in rete, deve renderne disponibile il codice con la stessa licenza.
- **ACDC e Cityscapes** (da cui deriva Foggy Cityscapes): solo uso non commerciale. I dati non sono ridistribuiti in questo repository; i risultati di ACDC, Cityscapes e Foggy Cityscapes nella release sono rappresentazioni astratte (per ACDC, licenza punto 2.3; il punto 2.2 chiede di citare il dataset).
- **ExDark**: annotazioni e suddivisioni con gli ExDark Dataset Research Use Terms 1.0 (solo ricerca accademica non commerciale); le immagini restano dei rispettivi titolari. I dati non sono ridistribuiti in questo repository.
- **COCO**: annotazioni CC BY 4.0; le immagini Flickr hanno ciascuna la propria licenza. I dati non sono ridistribuiti in questo repository.
- **HomeObjects-3K**: AGPL-3.0.
- **BDD100K**: dati ed etichette solo per uso educativo, di ricerca e non profit. I dati non sono ridistribuiti in questo repository.
- **Pesi delle reti**: Faster R-CNN e SSDlite BSD-3-Clause (torchvision), YOLOv8n e YOLO11n AGPL-3.0 (Ultralytics). I pesi non sono nel repository: si scaricano dai link della tabella sopra.
- **Dipendenze principali**, come dichiarato dai pacchetti installati: Ultralytics AGPL-3.0, PyTorch e torchmetrics Apache-2.0, torchvision BSD, pycocotools FreeBSD, imagecorruptions Apache. Tutte sono compatibili con l'AGPL-3.0 del progetto.

## Problemi noti

- **Perturbazione `fog` di imagecorruptions con NumPy 2.** `imagecorruptions` 1.1.2, l'ultima versione, usa `np.float_`, rimosso in NumPy 2.0. `src/boss_bench/domain/perturbations/corruptions.py` lo ridefinisce come alias di `np.float64` prima di importare la libreria, quindi la nebbia funziona a ogni intensità; l'alias va tolto se una versione futura della libreria smette di usarlo.
