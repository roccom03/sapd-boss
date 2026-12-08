# Prompt per Claude Code (Edoardo)

Clona la repo, apri Claude Code nella cartella e incolla tutto il blocco qui sotto.

```text
Lavoriamo al progetto universitario SAPD "BOSS" (Blind Oriented Suggester System).
Il gruppo realizza un banco di prova riproducibile che misura quanto peggiorano le reti
di object detection con pioggia, nebbia, buio, controluce, sfocatura, rumore e JPEG.

Prima di scrivere qualsiasi cosa leggi:
- ASSIGNMENT_DESIGN_PATTERN.md (cosa va consegnato e scadenza: 13/12/2026 ore 23:59)
- capitoli/chapter_ad.tex (architettura, requisiti RNF, pattern già scelti)
- capitoli/chapter1.tex e main.tex (stile e struttura del documento)

La mia parte sono due design pattern: Adapter (dataset e reti) e Strategy (metriche).
Decorator, Command e Builder li scrive Rocco: non toccarli.

Per ciascuno dei miei due pattern produci:
1. il problema che risolve in BOSS;
2. un diagramma delle classi con i nostri nomi di classe e i ruoli GoF;
3. un diagramma di sequenza;
4. come funziona;
5. a cosa serve nell'applicazione e quali requisiti RF/RNF soddisfa;
6. l'alternativa scartata e perché.

Regole:
- Scrivi in italiano, nello stesso stile dei capitoli esistenti, salvo istruzioni diverse
  dell'attività su Teams (chiedimele).
- Testo in capitoli/dp/adapter.tex e capitoli/dp/strategy.tex, come \section, senza preambolo.
- Sorgenti dei diagrammi in PlantUML in figure/src/, immagini esportate in figure/
  (risoluzione leggibile in stampa).
- Non modificare main.tex, chapter1.tex o chapter_ad.tex: l'unione la fa Rocco.
- Resta coerente con il capitolo AD: formato comune boss.perception/0.1, registri a plug-in,
  configurazione YAML, architettura a strati.
- Non inventare risultati, codice esistente o citazioni. Se il codice della piattaforma non c'è,
  presenta le classi come progettazione. Se qualcosa non è chiaro, chiedimelo.
- Prima di proporre le classi, elencami nomi e interfacce così li concordo con Rocco.
- Verifica che i tuoi file compilino (usa un file di prova fuori dalla repo).
- Lavora sul branch design-pattern-edoardo. Chiedimi conferma prima di fare push,
  poi apri una pull request. Bozza entro venerdì 11/12.
```
