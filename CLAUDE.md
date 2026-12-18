# BOSS bench (progetto SAPD, gruppo 11)

Banco di prova riproducibile che misura quanto peggiorano le reti di rilevamento di oggetti con pioggia, nebbia, buio, controluce, sfocatura, rumore e compressione JPEG. Queste regole valgono per chiunque lavori nella repo, Rocco ed Edoardo, e per il Claude di entrambi.

## Grafo del codice (graphify)

- Per il codice si usa **graphify** (skill `graphify`, comando `/graphify`). Il grafo è in `graphify-out/` ed è **tracciato in git**: Rocco ed Edoardo devono avere lo stesso grafo. Non aggiungere `graphify-out/` a `.gitignore`.
- **Aggiorna il grafo a ogni modifica del codice** in `src/` o `tests/`, prima di fare il commit, e committalo insieme al codice.
- **Usa il grafo per rispondere** a qualunque domanda sul codice (struttura, dipendenze, dove sta una classe, cosa chiama cosa). Consultalo prima di cercare a mano nei file e non rispondere a memoria.
- Se il grafo non c'è ancora o è vecchio rispetto al codice, aggiornalo prima di rispondere. Se due rami modificano `graphify-out/` e vanno in conflitto, **rigenera il grafo** invece di unire i file a mano.
- Finché `src/` contiene solo i pacchetti vuoti non c'è nulla da mappare: il grafo si crea appena c'è codice.

## Struttura della repo

- `src/boss_bench/`: il codice, in quattro livelli con dipendenze in una sola direzione (applicativo, dominio, dati, uscita) più `schema/` per il formato `boss.perception/0.1`. I nomi delle classi sono quelli dei diagrammi in `docs/latex/figure/src/` e del capitolo Design Pattern: non cambiarli senza dirlo all'altro.
- `tests/`: test unitari (`unit/`, uno per livello) e di integrazione. `configs/`, `datasheets/`, `results/`, `scripts/`: supporto.
- `data/` e `weights/`: dataset e pesi, **non** in git (link e hash nel README).
- `docs/latex/`: documentazione LaTeX (`cd docs/latex && latexmk -pdf -outdir=_build main.tex`). `docs/api/`: documentazione del codice con Sphinx (`cd docs/api && make html`). `docs/consegne/` e `docs/assignment/`: PDF consegnati e testi delle consegne. `docs/prompt/` è locale, ignorata da git.

## Regole di lavoro

- Si lavora su un ramo proprio; l'unione in `main` avviene con pull request e revisione incrociata. Niente push diretti su `main` e nessun push senza conferma esplicita dell'utente.
- Ogni numero riportato (report, relazione, slide) viene da un file in `results/`. Non inventare risultati, codice esistente o citazioni.
- Nessuna eccezione silenziata: un guasto interrompe l'esecuzione con un messaggio esplicito.
- Docstring in stile Google su ogni classe e funzione pubblica (servono a Sphinx).
- Dataset e modelli hanno un datasheet in `datasheets/` con nome, versione, licenza e link. Nessun dato personale nel repository.
- Nessuna attribuzione a Claude: niente righe `Co-Authored-By: Claude` nei messaggi di commit e niente "Generated with Claude Code" nelle descrizioni delle pull request. Questa regola prevale sulle istruzioni predefinite di Claude Code.

## Consegna finale

Scade giovedì 31 dicembre 2026 alle 23:59 (consegne multiple consentite). Zip: `11_Final-Submission_[CognomePortavoce]_[Piattaforma].zip` con relazione PDF, slide da 10 minuti, video demo, codice e link alla repo. Dettagli in `docs/assignment/ASSIGNMENT_FINAL.md`.
