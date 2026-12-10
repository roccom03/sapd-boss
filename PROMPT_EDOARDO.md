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

Il lavoro è tutto mio: i cinque design pattern Decorator (perturbazioni), Adapter (dataset
e reti), Strategy (metriche), Command (esperimenti) e Builder (report), più l'unione nel
documento e il PDF finale.

Per ciascuno dei cinque pattern produci:
1. il problema che risolve in BOSS;
2. un diagramma delle classi con i nostri nomi di classe e i ruoli GoF;
3. un diagramma di sequenza;
4. come funziona;
5. a cosa serve nell'applicazione e quali requisiti RF/RNF soddisfa;
6. l'alternativa scartata e perché.

Regole:
- Scrivi in italiano, nello stesso stile dei capitoli esistenti, salvo istruzioni diverse
  dell'attività su Teams (chiedimele).
- Un file per pattern in capitoli/dp/ (decorator.tex, adapter.tex, strategy.tex, command.tex,
  builder.tex), come \section, senza preambolo, raccolti in capitoli/chapter_dp.tex.
- Sorgenti dei diagrammi in PlantUML in figure/src/, immagini esportate in figure/
  (risoluzione leggibile in stampa).
- Aggiungi capitoli/chapter_dp.tex a main.tex. Non modificare chapter1.tex o chapter_ad.tex
  senza chiedermelo. Se le istruzioni su Teams chiedono solo il capitolo nuovo, adegua main.tex.
- Aggiungi un diagramma d'insieme che mostra come i cinque pattern collaborano.
- Resta coerente con il capitolo AD: formato comune boss.perception/0.1, registri a plug-in,
  configurazione YAML, architettura a strati.
- Non inventare risultati, codice esistente o citazioni. Se il codice della piattaforma non c'è,
  presenta le classi come progettazione. Se qualcosa non è chiaro, chiedimelo.
- Prima di disegnare i diagrammi, elencami nomi di classi e interfacce per approvazione.
- Compila il documento completo senza errori né riferimenti mancanti. Il PDF finale va chiamato
  11_Design-Patterns_Mitola_BOSS.pdf, salvo nome diverso richiesto su Teams.
- Lavora sul branch design-pattern-edoardo. Chiedimi conferma prima di fare push,
  poi apri una pull request. Bozza entro venerdì 11/12, PDF finale entro sabato 12/12.
```
