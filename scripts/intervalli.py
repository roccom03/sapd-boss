"""Calcola gli intervalli di confidenza bootstrap dai file completi dei risultati.

I file dei risultati contengono i rilevamenti ma non la verità di riferimento: lo script
rilegge le annotazioni con gli adattatori dei dataset (servono quindi i dati in ``data/``),
abbina i rilevamenti di ogni immagine una volta sola (:func:`~boss_bench.output.bootstrap.match_image`)
e ricava gli intervalli con le funzioni di :mod:`boss_bench.output.bootstrap`.

Per ogni esecuzione del registro ``results/run_log.jsonl`` (l'ultima per file) scrive:

* ``valore``: l'intervallo della statistica in ogni condizione;
* ``appaiato``: se l'esecuzione ha il riferimento pulito, il peggioramento di ogni condizione
  perturbata, ricampionando le stesse immagini nelle due condizioni.

In più, dai confronti di ``configs/intervalli.yaml``:

* ``appaiato`` tra due dataset con le stesse immagini (stesso ``image_id``), come
  Cityscapes e Foggy Cityscapes o le coppie di ACDC;
* ``indipendente`` tra due dataset con immagini diverse, ricampionate a parte, come i
  sottoinsiemi di BDD100K.

Il peggioramento è sempre orientato in modo che un valore positivo voglia dire "peggio":
per la mAP è il calo relativo ``(rif - conf) / rif`` (appaiato) o la differenza ``rif - conf``
(indipendente), per la quota di mancati la differenza ``conf - rif``. Il campo ``misura`` di
ogni riga lo dice per esteso.

Come nella valutazione del banco, si tengono solo i rilevamenti delle classi annotate dal
dataset (:attr:`~boss_bench.data.adapters.DatasetAdapter.annotated_classes`). Le statistiche
sono ``mAP@.50`` (tutte le aree), ``mAP@.50_large`` (oggetti oltre 96x96 px) e la quota di
oggetti grandi mancati alla soglia operativa (:class:`~boss_bench.domain.metrics.MissRateLarge`,
confidenza >= 0,25 e IoU >= 0,5): per quest'ultima il bootstrap è scritto qui, con la funzione
generica :func:`~boss_bench.output.bootstrap.bootstrap`.

I risultati vanno in ``results/intervalli/<serie>.jsonl``, uno per serie, e in
``results/intervalli/confronti.jsonl`` per i confronti tra dataset. Un file o un'immagine
mancante, o due dataset appaiati con immagini diverse, fermano lo script con un errore.

Uso::

    python scripts/intervalli.py --root . [--serie acdc_coppie ...] [--archivio ../sapd-boss-risultati]
"""

from __future__ import annotations

import argparse
import gzip
import json
import time
from collections.abc import Iterator
from dataclasses import asdict
from pathlib import Path
from typing import Any

import yaml

import numpy as np

from boss_bench.domain.metrics import SIZE_RANGES, MissRateLarge, box_area, matched_ground_truth
from boss_bench.output.bootstrap import (
    ImageMatches,
    Interval,
    UndefinedStatistic,
    bootstrap,
    difference_interval,
    map50_interval,
    match_image,
    paired_drop_interval,
)
from boss_bench.schema import Detection, condition_label

PULITO = "clean"
"""Etichetta della condizione di riferimento pulita."""


class StatisticaMap:
    """mAP@.50 su una fascia di area, con le funzioni di :mod:`boss_bench.output.bootstrap`.

    Args:
        nome: Nome nei risultati, uguale a quello della metrica del banco.
        area: Fascia di area come in ``pycocotools``; ``None`` per tutte le aree.
    """

    misura_appaiata = "calo relativo della mAP: (rif - conf) / rif"
    misura_indipendente = "differenza di mAP: rif - conf"

    def __init__(self, nome: str, area: tuple[float, float] | None) -> None:
        self.nome, self.area = nome, area

    def per_immagine(self, rilevamenti: list[Detection], verita: list[Detection]) -> ImageMatches:
        """Abbinamento COCO dell'immagine (:func:`~boss_bench.output.bootstrap.match_image`)."""
        return match_image(rilevamenti, verita, area=self.area)

    @staticmethod
    def campione(immagini: list[ImageMatches]) -> dict[str, int]:
        """Dimensione del campione: il numero di immagini."""
        return {"immagini": len(immagini)}

    def valore(self, immagini: list[ImageMatches], **opzioni: Any) -> Interval:
        """Intervallo della mAP su un insieme di immagini."""
        return map50_interval(immagini, **opzioni)

    def appaiato(self, rif: dict[str, ImageMatches], conf: dict[str, ImageMatches], **opzioni: Any) -> Interval:
        """Intervallo del calo relativo, ricampionando le stesse immagini."""
        return paired_drop_interval(rif, conf, **opzioni)

    def indipendente(self, rif: list[ImageMatches], conf: list[ImageMatches], **opzioni: Any) -> Interval:
        """Intervallo della differenza tra due insiemi di immagini diverse."""
        return difference_interval(rif, conf, **opzioni)


class StatisticaMancati:
    """Quota di oggetti grandi mancati, con le regole di :class:`~boss_bench.domain.metrics.MissRate`.

    Ogni immagine si riduce a due numeri, oggetti grandi annotati e oggetti grandi mancati; la
    quota di un ricampionamento è il rapporto delle somme. Un ricampionamento senza oggetti
    grandi non è definito e la funzione :func:`~boss_bench.output.bootstrap.bootstrap` lo conta
    in ``undefined``.
    """

    misura_appaiata = "aumento della quota di mancati: conf - rif"
    misura_indipendente = misura_appaiata

    def __init__(self) -> None:
        self.metrica = MissRateLarge()
        self.nome = self.metrica.name

    def per_immagine(self, rilevamenti: list[Detection], verita: list[Detection]) -> tuple[int, int]:
        """Restituisce ``(mancati, totale)`` degli oggetti grandi dell'immagine."""
        basso, alto = SIZE_RANGES[self.metrica.size]
        tenuti = [d for d in rilevamenti if d.score >= self.metrica.score_threshold]
        trovati = matched_ground_truth(tenuti, verita, self.metrica.iou_threshold)
        grandi = [i for i, g in enumerate(verita) if basso <= box_area(g) < alto]
        return sum(i not in trovati for i in grandi), len(grandi)

    @staticmethod
    def _quota(conteggi: np.ndarray, indici: np.ndarray) -> float:
        mancati, totale = conteggi[indici].sum(axis=0)
        if totale == 0:
            raise UndefinedStatistic("nessun oggetto grande nel ricampionamento: la quota non è definita")
        return float(mancati / totale)

    @staticmethod
    def campione(immagini: list[tuple[int, int]]) -> dict[str, int]:
        """Dimensione del campione: immagini e oggetti grandi annotati."""
        return {"immagini": len(immagini), "oggetti_grandi": int(sum(totale for _, totale in immagini))}

    def valore(self, immagini: list[tuple[int, int]], **opzioni: Any) -> Interval:
        """Intervallo della quota di mancati su un insieme di immagini."""
        c = np.array(immagini, dtype=float).reshape(-1, 2)
        return bootstrap(lambda i: self._quota(c, i), [len(c)], **opzioni)

    def appaiato(self, rif: dict[str, tuple[int, int]], conf: dict[str, tuple[int, int]], **opzioni: Any) -> Interval:
        """Intervallo dell'aumento della quota, ricampionando le stesse immagini.

        Raises:
            ValueError: Se le due condizioni non hanno le stesse immagini.
        """
        if rif.keys() != conf.keys():
            raise ValueError(f"immagini diverse nelle due condizioni: {len(rif.keys() ^ conf.keys())} non appaiate")
        ids = sorted(rif)
        r = np.array([rif[i] for i in ids], dtype=float).reshape(-1, 2)
        k = np.array([conf[i] for i in ids], dtype=float).reshape(-1, 2)
        return bootstrap(lambda i: self._quota(k, i) - self._quota(r, i), [len(ids)], **opzioni)

    def indipendente(self, rif: list[tuple[int, int]], conf: list[tuple[int, int]], **opzioni: Any) -> Interval:
        """Intervallo dell'aumento della quota tra due insiemi di immagini diverse."""
        r = np.array(rif, dtype=float).reshape(-1, 2)
        k = np.array(conf, dtype=float).reshape(-1, 2)
        return bootstrap(lambda ir, ik: self._quota(k, ik) - self._quota(r, ir), [len(r), len(k)], **opzioni)


STATISTICHE = {
    "map50": lambda: StatisticaMap("mAP@.50", None),
    "map50_large": lambda: StatisticaMap("mAP@.50_large", (96.0**2, 1e10)),
    "miss_rate_large": StatisticaMancati,
}
"""Statistiche disponibili, per chiave di ``configs/intervalli.yaml``."""

CHIAVI_CONFIGURAZIONE = ("resamples", "seed", "level", "statistics", "paired", "independent")
"""Chiavi di ``configs/intervalli.yaml``: tutte obbligatorie, nessun'altra ammessa."""

Abbinamenti = dict[str, dict[str, dict[str, Any]]]
"""Per statistica, per condizione, per ``image_id``: il riassunto dell'immagine."""


def leggi_configurazione(percorso: Path) -> dict[str, Any]:
    """Legge e controlla ``configs/intervalli.yaml``.

    Args:
        percorso: File YAML.

    Returns:
        La configurazione, con tutte le chiavi di :data:`CHIAVI_CONFIGURAZIONE`.

    Raises:
        ValueError: Se il file non è un dizionario, se manca o è in più una chiave (per esempio
            un refuso come ``indipendent``) o se una statistica è sconosciuta.
    """
    with percorso.open(encoding="utf-8") as f:
        dati = yaml.safe_load(f)
    if not isinstance(dati, dict):
        raise ValueError(f"{percorso}: atteso un dizionario, trovato {type(dati).__name__}")
    mancanti = sorted(set(CHIAVI_CONFIGURAZIONE) - set(dati))
    if mancanti:
        raise ValueError(f"{percorso}: mancano {mancanti}")
    estranee = sorted(set(dati) - set(CHIAVI_CONFIGURAZIONE))
    if estranee:
        raise ValueError(f"{percorso}: chiavi sconosciute {estranee}; ammesse {list(CHIAVI_CONFIGURAZIONE)}")
    sconosciute = set(dati["statistics"]) - set(STATISTICHE)
    if sconosciute:
        raise ValueError(f"{percorso}: statistiche sconosciute {sorted(sconosciute)}; ammesse {sorted(STATISTICHE)}")
    for chiave in ("paired", "independent"):
        if dati[chiave] is None:
            dati[chiave] = []
        if not isinstance(dati[chiave], list):
            raise ValueError(f"{percorso}: {chiave} deve essere una lista, trovato {dati[chiave]!r}")
        for coppia in dati[chiave]:
            if set(coppia) != {"reference", "target"}:
                raise ValueError(f"{percorso}: ogni voce di {chiave} vuole reference e target, trovato {coppia}")
    return dati


def leggi_registro(registro: Path) -> dict[str, dict[str, Any]]:
    """Legge il registro delle esecuzioni, tenendo l'ultima esecuzione di ogni file.

    Args:
        registro: File ``run_log.jsonl``.

    Returns:
        Da ``results_path`` al record dell'esecuzione, nell'ordine della prima comparsa.

    Raises:
        FileNotFoundError: Se il registro non esiste.
        ValueError: Se a una riga manca un campo necessario.
    """
    esecuzioni: dict[str, dict[str, Any]] = {}
    with registro.open(encoding="utf-8") as righe:
        for numero, riga in enumerate(righe, start=1):
            if not riga.strip():
                continue
            record = json.loads(riga)
            for campo in ("results_path", "run_id", "commit", "config"):
                if campo not in record:
                    raise ValueError(f"{registro}, riga {numero}: manca {campo!r}")
            for campo in ("dataset", "network"):
                if campo not in record["config"]:
                    raise ValueError(f"{registro}, riga {numero}: manca config.{campo}")
            esecuzioni[record["results_path"]] = record
    return esecuzioni


def apri_risultati(root: Path, percorso: str, archivio: Path | None) -> Iterator[str]:
    """Restituisce le righe di un file completo dei risultati.

    Args:
        root: Radice del repository.
        percorso: ``results_path`` del registro.
        archivio: Cartella con le copie gzip (``<percorso>.gz``), usata se il file manca.

    Yields:
        Le righe del file.

    Raises:
        FileNotFoundError: Se il file non c'è né in chiaro né nell'archivio.
    """
    chiaro = root / percorso
    if chiaro.is_file():
        with chiaro.open(encoding="utf-8") as f:
            yield from f
        return
    if archivio is not None:
        compresso = archivio / (percorso + ".gz")
        if compresso.is_file():
            with gzip.open(compresso, "rt", encoding="utf-8") as f:
                yield from f
            return
    raise FileNotFoundError(f"file completo non trovato: {chiaro}" + (f" né in {archivio}" if archivio else ""))


def abbina(
    righe: Iterator[str],
    verita: dict[str, list[Detection]],
    annotate: frozenset[str],
    statistiche: dict[str, Any],
    origine: str,
) -> Abbinamenti:
    """Riassume i rilevamenti di ogni immagine e condizione rispetto alla verità di riferimento.

    Args:
        righe: Righe del file completo dei risultati.
        verita: Oggetti annotati per ``image_id``.
        annotate: Classi annotate dal dataset; gli altri rilevamenti si scartano.
        statistiche: Da chiave a statistica (valori di :data:`STATISTICHE` già creati).
        origine: Nome del file, per i messaggi d'errore.

    Returns:
        Gli abbinamenti per statistica, condizione e immagine.

    Raises:
        ValueError: Se un'immagine non è nel dataset o una condizione non ha tutte le
            immagini del dataset.
    """
    risultato: Abbinamenti = {s: {} for s in statistiche}
    for riga in righe:
        if '"prediction"' not in riga:
            continue
        record = json.loads(riga)
        if record.get("record") != "prediction":
            continue
        immagine = record["image_id"]
        if immagine not in verita:
            raise ValueError(f"{origine}: l'immagine {immagine!r} non è nel dataset")
        condizione = condition_label(tuple((p["name"], p["severity"]) for p in record["perturbations"]))
        rilevamenti = [
            Detection(tuple(d["box"]), d["label"], d["score"]) for d in record["detections"] if d["label"] in annotate
        ]
        for chiave, statistica in statistiche.items():
            risultato[chiave].setdefault(condizione, {})[immagine] = statistica.per_immagine(rilevamenti, verita[immagine])
    for s in statistiche:
        if not risultato[s]:
            raise ValueError(f"{origine}: nessun rilevamento nel file")
        for condizione, immagini in risultato[s].items():
            if immagini.keys() != verita.keys():
                raise ValueError(
                    f"{origine}: la condizione {condizione} ha {len(immagini)} immagini, il dataset {len(verita)}"
                )
    return risultato


def record_intervallo(tipo: str, statistica: Any, rete: str, intervallo: Interval, **campi: Any) -> dict[str, Any]:
    """Prepara una riga del file degli intervalli.

    Args:
        tipo: ``valore``, ``appaiato`` o ``indipendente``.
        statistica: La statistica (valore di :data:`STATISTICHE` già creato).
        rete: Nome della rete.
        intervallo: Esito del bootstrap.
        **campi: Riferimento, confronto, dimensione del campione, fonti e commit.

    Returns:
        Il record, serializzabile in JSON.
    """
    misura = {"valore": "valore", "appaiato": statistica.misura_appaiata,
              "indipendente": statistica.misura_indipendente}[tipo]
    return {"tipo": tipo, "statistica": statistica.nome, "misura": misura, "rete": rete, **campi, **asdict(intervallo)}


def intervalli_esecuzione(
    abbinamenti: Abbinamenti, statistiche: dict[str, Any], esecuzione: dict[str, Any], opzioni: dict[str, Any]
) -> list[dict[str, Any]]:
    """Intervalli di un'esecuzione: valore in ogni condizione e peggioramento dal pulito.

    Args:
        abbinamenti: Abbinamenti dell'esecuzione (:func:`abbina`).
        statistiche: Le statistiche usate per gli abbinamenti.
        esecuzione: Record del registro.
        opzioni: ``resamples``, ``seed`` e ``level`` del bootstrap.

    Returns:
        I record degli intervalli.
    """
    rete, dataset = esecuzione["config"]["network"], esecuzione["config"]["dataset"]
    comuni = {"fonti": [esecuzione["results_path"]], "commit": [esecuzione["commit"]]}
    righe = []
    for chiave, condizioni in abbinamenti.items():
        statistica = statistiche[chiave]
        for condizione, immagini in sorted(condizioni.items(), key=lambda c: (c[0] != PULITO, c[0])):
            valore = statistica.valore(list(immagini.values()), **opzioni)
            righe.append(record_intervallo("valore", statistica, rete, valore,
                                           confronto={"dataset": dataset, "condizione": condizione},
                                           campione=statistica.campione(list(immagini.values())), **comuni))
            if condizione != PULITO and PULITO in condizioni:
                calo = statistica.appaiato(condizioni[PULITO], immagini, **opzioni)
                righe.append(record_intervallo(
                    "appaiato", statistica, rete, calo,
                    riferimento={"dataset": dataset, "condizione": PULITO},
                    confronto={"dataset": dataset, "condizione": condizione},
                    campione={"riferimento": statistica.campione(list(condizioni[PULITO].values())),
                              "confronto": statistica.campione(list(immagini.values()))},
                    **comuni))
    return righe


def intervalli_confronti(
    pulite: dict[tuple[str, str], tuple[Abbinamenti, dict[str, Any]]],
    statistiche: dict[str, Any],
    configurazione: dict[str, Any],
    opzioni: dict[str, Any],
) -> list[dict[str, Any]]:
    """Intervalli dei confronti tra dataset di ``configs/intervalli.yaml``.

    Si usa la condizione pulita di ogni esecuzione. Un confronto di cui manca una delle due
    esecuzioni per una rete si salta per quella rete: il registro può contenere solo alcune
    serie.

    Args:
        pulite: Da ``(rete, dataset)`` agli abbinamenti e al record dell'esecuzione.
        statistiche: Le statistiche usate per gli abbinamenti.
        configurazione: La configurazione letta da :func:`leggi_configurazione`.
        opzioni: ``resamples``, ``seed`` e ``level`` del bootstrap.

    Returns:
        I record degli intervalli.

    Raises:
        ValueError: Se due dataset appaiati non hanno le stesse immagini.
    """
    reti = sorted({rete for rete, _ in pulite})
    righe = []
    for tipo, voci in (("appaiato", configurazione["paired"]), ("indipendente", configurazione["independent"])):
        for voce in voci:
            for rete in reti:
                rif, conf = pulite.get((rete, voce["reference"])), pulite.get((rete, voce["target"]))
                if rif is None or conf is None:
                    continue
                for chiave, statistica in statistiche.items():
                    a, b = rif[0][chiave][PULITO], conf[0][chiave][PULITO]
                    if tipo == "appaiato":
                        intervallo = statistica.appaiato(a, b, **opzioni)
                    else:
                        intervallo = statistica.indipendente(list(a.values()), list(b.values()), **opzioni)
                    righe.append(record_intervallo(
                        tipo, statistica, rete, intervallo,
                        riferimento={"dataset": voce["reference"], "condizione": PULITO},
                        confronto={"dataset": voce["target"], "condizione": PULITO},
                        campione={"riferimento": statistica.campione(list(a.values())),
                                  "confronto": statistica.campione(list(b.values()))},
                        fonti=[rif[1]["results_path"], conf[1]["results_path"]],
                        commit=sorted({rif[1]["commit"], conf[1]["commit"]})))
    return righe


def scrivi(percorso: Path, righe: list[dict[str, Any]]) -> None:
    """Scrive i record in JSON Lines, uno per riga."""
    percorso.parent.mkdir(parents=True, exist_ok=True)
    with percorso.open("w", encoding="utf-8", newline="\n") as f:
        for riga in righe:
            f.write(json.dumps(riga, ensure_ascii=False) + "\n")


def controlla_uscita(esecuzioni: dict[str, dict[str, Any]], uscita: Path, root: Path) -> None:
    """Impedisce che gli intervalli di una prova ridotta sovrascrivano quelli veri.

    Args:
        esecuzioni: Da percorso dei risultati a record del registro.
        uscita: Cartella in cui si scriverebbero gli intervalli.
        root: Radice del repository.

    Raises:
        ValueError: Se un'esecuzione viene da ``results/prova-*`` e l'uscita è
            ``results/intervalli``.
    """
    prove = sorted(p for p in esecuzioni if any(parte.startswith("prova-") for parte in Path(p).parts))
    if prove and uscita.resolve() == (root / "results" / "intervalli").resolve():
        raise ValueError(
            f"{prove[0]} viene da una prova ridotta: i suoi intervalli sovrascriverebbero quelli in "
            "results/intervalli; indicare un'altra cartella con --uscita"
        )


def main(argv: list[str] | None = None) -> None:
    """Punto d'ingresso da riga di comando."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--root", type=Path, default=Path("."), help="radice del repository")
    parser.add_argument("--config", type=Path, default=Path("configs/intervalli.yaml"))
    parser.add_argument("--registro", type=Path, default=Path("results/run_log.jsonl"))
    parser.add_argument("--serie", nargs="*", help="solo queste serie (cartelle di results/)")
    parser.add_argument("--archivio", type=Path, help="cartella con i file completi in gzip")
    parser.add_argument(
        "--uscita", type=Path,
        help="cartella dei file scritti (predefinita: intervalli/ accanto al registro, cioè results/intervalli)",
    )
    args = parser.parse_args(argv)
    if args.uscita is None:
        args.uscita = args.registro.parent / "intervalli"

    from boss_bench.application.commands import Components  # import lento: solo da riga di comando

    root = args.root.resolve()
    configurazione = leggi_configurazione(root / args.config)
    opzioni = {k: configurazione[k] for k in ("resamples", "seed", "level")}
    statistiche = {chiave: STATISTICHE[chiave]() for chiave in configurazione["statistics"]}
    esecuzioni = leggi_registro(root / args.registro)
    controlla_uscita(esecuzioni, root / args.uscita, root)
    componenti = Components.from_directory(root)
    verita_cache: dict[tuple[str, Any], tuple[dict[str, list[Detection]], frozenset[str]]] = {}
    per_serie: dict[str, list[dict[str, Any]]] = {}
    pulite: dict[tuple[str, str], tuple[Abbinamenti, dict[str, Any]]] = {}
    for percorso, esecuzione in esecuzioni.items():
        serie = Path(percorso).parent.name
        if args.serie and serie not in args.serie:
            continue
        inizio = time.time()
        dataset, max_images = esecuzione["config"]["dataset"], esecuzione["config"].get("max_images")
        if (dataset, max_images) not in verita_cache:
            adattatore = componenti.datasets.create(dataset, max_images=max_images)
            verita = {s.image_id: list(s.ground_truth) for s in adattatore.samples()}
            verita_cache[(dataset, max_images)] = (verita, adattatore.annotated_classes)
        verita, annotate = verita_cache[(dataset, max_images)]
        abbinamenti = abbina(apri_risultati(root, percorso, args.archivio), verita, annotate, statistiche, percorso)
        per_serie.setdefault(serie, []).extend(intervalli_esecuzione(abbinamenti, statistiche, esecuzione, opzioni))
        if PULITO in abbinamenti[configurazione["statistics"][0]]:
            pulite[(esecuzione["config"]["network"], dataset)] = (abbinamenti, esecuzione)
        print(f"{percorso}: {time.time() - inizio:.0f} s", flush=True)
    for serie, righe in per_serie.items():
        scrivi(root / args.uscita / f"{serie}.jsonl", righe)
        print(f"scritto {args.uscita / serie}.jsonl ({len(righe)} intervalli)")
    confronti = intervalli_confronti(pulite, statistiche, configurazione, opzioni)
    if confronti:
        nome = "confronti.jsonl" if not args.serie else f"confronti_{'_'.join(sorted(args.serie))}.jsonl"
        scrivi(root / args.uscita / nome, confronti)
        print(f"scritto {args.uscita / nome} ({len(confronti)} intervalli)")


if __name__ == "__main__":
    main()
