# BOSS bench

Banco di prova riproducibile che misura quanto peggiorano le reti di rilevamento di oggetti con pioggia, nebbia, buio, controluce, sfocatura, rumore e compressione JPEG. Progetto del corso SAPD, gruppo 11.

Il banco confronta quattro reti (Faster R-CNN e SSDlite di torchvision, YOLOv8n e YOLO11n di Ultralytics) su dataset puliti a cui si applicano perturbazioni sintetiche (COCO, HomeObjects-3K) e su dataset raccolti in condizioni reali avverse (ACDC, Foggy Cityscapes, BDD100K, ExDark). Tutti i risultati sono scritti nel formato comune `boss.perception/0.1` (JSON Lines, UTF-8), definito e validato in `src/boss_bench/schema/`.

> Stato: in sviluppo. È pronto il formato `boss.perception/0.1` (classi, lettura, scrittura, validazione); livello dati, reti, perturbazioni, metriche e report sono in lavorazione.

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

Con [uv](https://docs.astral.sh/uv/) gli stessi comandi diventano `uv pip install ...`.

## Test

```bash
pytest
```

## Documentazione del codice

La documentazione dell'API si genera con Sphinx dalle docstring (stile Google):

```bash
cd docs/api && make html
```

Le pagine finiscono in `docs/api/_build/html/index.html`.

## Riprodurre il report

*Da completare.* Il comando unico che scarica i pesi, esegue tutti gli esperimenti e rigenera il report sarà in `scripts/`.

## Dataset e pesi

Dataset e pesi sono troppo grandi per git: vanno messi in `data/` e `weights/`, che il repository ignora. Per ciascuno serviranno link di download e hash SHA-256 per verificare il file.

| Risorsa | Tipo | Link | SHA-256 |
|---|---|---|---|
| COCO | dataset | da aggiungere | da aggiungere |
| HomeObjects-3K | dataset | da aggiungere | da aggiungere |
| ACDC | dataset | da aggiungere | da aggiungere |
| Foggy Cityscapes | dataset | da aggiungere | da aggiungere |
| BDD100K | dataset | da aggiungere | da aggiungere |
| ExDark | dataset | da aggiungere | da aggiungere |
| Faster R-CNN (torchvision) | pesi | da aggiungere | da aggiungere |
| SSDlite (torchvision) | pesi | da aggiungere | da aggiungere |
| YOLOv8n (Ultralytics) | pesi | da aggiungere | da aggiungere |
| YOLO11n (Ultralytics) | pesi | da aggiungere | da aggiungere |

Le schede complete (versione, licenza, link) saranno in `datasheets/`.

## Licenze

- **Codice del progetto**: licenza da decidere.
- **ACDC e Cityscapes** (da cui deriva Foggy Cityscapes): solo uso non commerciale. I dati non sono ridistribuiti in questo repository.
- **Altri dataset e pesi**: licenze da riportare nei datasheet.
- **Dipendenze principali**, come dichiarato dai pacchetti installati: Ultralytics AGPL-3.0, PyTorch e torchmetrics Apache-2.0, torchvision BSD, pycocotools FreeBSD, imagecorruptions Apache. La licenza AGPL-3.0 di Ultralytics va tenuta presente nella scelta della licenza del codice.

## Problemi noti

- **Perturbazione `fog` di imagecorruptions con NumPy 2.** `imagecorruptions` 1.1.2 usa `np.float_`, rimosso in NumPy 2.0: `corrupt(..., corruption_name="fog")` fallisce con `AttributeError` a ogni severità. Le altre perturbazioni usate (rumore gaussiano, sfocatura di movimento, compressione JPEG) funzionano. La soluzione è in carico a chi sviluppa le perturbazioni.
