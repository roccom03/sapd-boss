# Assignment: Design Pattern (SAPD)

**Scadenza: domenica 13 dicembre 2026, ore 23:59.** Le consegne in ritardo non vengono valutate.

## Cosa chiede il docente

Un documento **PDF** con:

- i **diagrammi** dei design pattern usati nella piattaforma che stiamo implementando;
- per ogni pattern, **come funziona** e **a cosa serve** nella nostra applicazione.

## Consegna

- Nella sezione **Attività** del team, solo nell'attività del macro-tema del nostro gruppo.
- Carica il file **solo il portavoce**, che poi preme **"Consegna" / "Turn in"**.
- Per i punti bonus: rispettare la scadenza e consegnare materiale coerente con i requisiti.

## Prima di iniziare

- [ ] Aprire l'attività del nostro macro-tema e leggere le **istruzioni dettagliate** (lingua, formato, lunghezza, nome del file). Se contraddicono questo file, valgono quelle.
- [ ] Decidere se il PDF è cumulativo (Literature Review + Architectural Design + Design Pattern) o solo il capitolo nuovo.

## Pattern da documentare

Sono i cinque già dichiarati in `capitoli/chapter_ad.tex` (sezione "Pattern architetturali").

| Pattern | Uso in BOSS | Chi |
|---|---|---|
| Decorator | composizione delle perturbazioni, intensità 1-5, seme fisso | Edoardo |
| Adapter | dataset e reti convertiti in `boss.perception/0.1` | Edoardo |
| Strategy | metriche intercambiabili (mAP, richiamo, ECE, calo relativo) | Edoardo |
| Command | esperimento descritto da YAML, eseguibile e ripetibile | Edoardo |
| Builder | costruzione del report di robustezza | Edoardo |

Edoardo cura anche il diagramma d'insieme, l'unione nel documento e il PDF finale. Il caricamento su Teams resta al portavoce.

## Per ogni pattern

- [ ] Problema che risolve in BOSS
- [ ] Diagramma delle classi, con i nomi delle nostre classi e i ruoli GoF
- [ ] Diagramma di sequenza
- [ ] Spiegazione del funzionamento
- [ ] Scopo nell'applicazione e requisiti soddisfatti (RF / RNF)
- [ ] Alternativa scartata (già abbozzata nel capitolo AD)

## Chiusura

- [ ] Nomi di classi e metodi coerenti tra i cinque pattern, i diagrammi e l'eventuale codice
- [ ] Un diagramma d'insieme che mostra come i pattern collaborano
- [ ] Compilazione LaTeX senza errori né riferimenti mancanti
- [ ] Rilettura finale del PDF
- [ ] Caricamento del PDF e click su "Consegna"

## Calendario proposto

| Entro | Cosa |
|---|---|
| mer 9 | istruzioni lette, nomi e interfacce comuni concordati |
| ven 11 | bozze dei cinque pattern con diagrammi |
| sab 12 | unione, revisione, PDF finale |
| dom 13 | consegna (meglio nel pomeriggio, non alle 23:50) |
