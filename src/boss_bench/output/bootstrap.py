"""Intervalli di confidenza bootstrap sulle immagini.

Il bootstrap ricampiona le immagini con ripetizione e ricalcola la statistica su ogni
ricampionamento; l'intervallo è dato dai percentili (bootstrap percentile).

Ricalcolare la mAP con TorchMetrics a ogni ricampionamento costa circa un secondo e mezzo su
400 immagini: con 1000 ricampionamenti per rete e condizione sono decine di ore. Qui
l'abbinamento COCO a IoU 0,50 si fa una volta sola per immagine (:func:`match_image`), perché
nella valutazione COCO ogni immagine si abbina da sola; un ricampionamento rimette insieme gli
abbinamenti e calcola l'AP a 101 punti come ``pycocotools`` (:func:`ap50`). Un test controlla
che sull'insieme originale il valore coincida con quello di :class:`~boss_bench.domain.metrics.MapAt50`.

Esempio::

    clean = {s.image_id: match_image(pred[s.image_id], s.ground_truth) for s in samples}
    drop = paired_drop_interval(clean, perturbed, seed=0)
"""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass

import numpy as np

from boss_bench.domain.metrics.base import iou
from boss_bench.schema import Detection

IOU_THRESHOLD = 0.5
"""Soglia di IoU dell'abbinamento, come la mAP@.50."""

MAX_DETECTIONS = 100
"""Rilevamenti tenuti per immagine e classe, come ``maxDets`` di ``pycocotools``."""

RECALL_POINTS = np.linspace(0.0, 1.0, 101)
"""Punti di richiamo dell'AP interpolata COCO."""


class UndefinedStatistic(ValueError):
    """La statistica non è definita su un insieme di immagini (per esempio nessun oggetto annotato).

    :func:`bootstrap` scarta e conta in :attr:`Interval.undefined` solo i ricampionamenti che
    sollevano questa eccezione: un ``ValueError`` di altra origine interrompe il calcolo.
    """


@dataclass(frozen=True)
class ImageMatches:
    """Esito dell'abbinamento COCO a IoU 0,50 di un'immagine, per classe.

    Attributes:
        scores: Punteggi dei rilevamenti tenuti, per classe.
        true_positive: Per ogni rilevamento in ``scores``, se è abbinato a un oggetto.
        n_ground_truth: Oggetti annotati per classe.
    """

    scores: dict[str, np.ndarray]
    true_positive: dict[str, np.ndarray]
    n_ground_truth: dict[str, int]


@dataclass(frozen=True)
class Interval:
    """Valore di una statistica con il suo intervallo di confidenza bootstrap.

    Attributes:
        value: Valore sull'insieme originale.
        low: Estremo inferiore.
        high: Estremo superiore.
        level: Livello di confidenza, per esempio 0,95.
        resamples: Ricampionamenti su cui la statistica è definita.
        undefined: Ricampionamenti scartati perché la statistica non vi è definita.
    """

    value: float
    low: float
    high: float
    level: float
    resamples: int
    undefined: int


def match_image(
    predictions: Sequence[Detection],
    ground_truth: Sequence[Detection],
    max_detections: int = MAX_DETECTIONS,
    area: tuple[float, float] | None = None,
) -> ImageMatches:
    """Abbina i rilevamenti di un'immagine agli oggetti annotati, come ``pycocotools``.

    Per ogni classe i rilevamenti sono ordinati per punteggio decrescente e ne restano i primi
    ``max_detections``; ognuno prende, tra gli oggetti ancora liberi della stessa classe, quello
    con IoU più alta, se almeno 0,50.

    Con ``area`` la valutazione è ristretta a una fascia di area, con le regole di
    ``pycocotools``: gli oggetti fuori fascia sono ignorati (un rilevamento li prende solo se
    non c'è un oggetto in fascia), e si scartano i rilevamenti abbinati a un oggetto ignorato e
    quelli non abbinati con area fuori fascia.

    Args:
        predictions: Rilevamenti della rete.
        ground_truth: Oggetti annotati.
        max_detections: Rilevamenti tenuti per classe.
        area: Fascia di area ``(minima, massima)`` in pixel quadrati, per esempio
            ``(96**2, 1e10)`` per gli oggetti grandi di COCO; ``None`` per tutte le aree.

    Returns:
        L'abbinamento per classe.
    """

    def outside(box: Sequence[float]) -> bool:
        size = (box[2] - box[0]) * (box[3] - box[1])
        return area is not None and not area[0] <= size <= area[1]

    scores, true_positive, n_ground_truth = {}, {}, {}
    for label in {d.label for d in predictions} | {g.label for g in ground_truth}:
        gts = sorted((g.box for g in ground_truth if g.label == label), key=outside)
        ignored = [outside(box) for box in gts]
        dets = sorted((d for d in predictions if d.label == label), key=lambda d: -d.score)[:max_detections]
        taken = [False] * len(gts)
        kept, hits = [], []
        for det in dets:
            best, match = IOU_THRESHOLD, -1
            for j, box in enumerate(gts):
                if taken[j]:
                    continue
                if match >= 0 and not ignored[match] and ignored[j]:
                    break
                overlap = iou(det.box, box)
                if overlap >= best:
                    best, match = overlap, j
            if match >= 0:
                taken[match] = True
                if ignored[match]:
                    continue
            elif outside(det.box):
                continue
            kept.append(det.score)
            hits.append(match >= 0)
        scores[label] = np.array(kept, dtype=float)
        true_positive[label] = np.array(hits, dtype=bool)
        n_ground_truth[label] = ignored.count(False)
    return ImageMatches(scores, true_positive, n_ground_truth)


def ap50(images: Sequence[ImageMatches]) -> float:
    """mAP@.50 di un insieme di immagini già abbinate, con l'AP a 101 punti di COCO.

    La media è sulle classi con almeno un oggetto annotato; una classe annotata senza
    rilevamenti vale 0.

    Args:
        images: Abbinamenti per immagine; la stessa immagine può comparire più volte.

    Returns:
        La mAP@.50.

    Raises:
        UndefinedStatistic: Se non c'è alcun oggetto annotato: la mAP non è definita.
    """
    totals: dict[str, int] = {}
    for image in images:
        for label, n in image.n_ground_truth.items():
            totals[label] = totals.get(label, 0) + n
    classes = sorted(label for label, n in totals.items() if n > 0)
    if not classes:
        raise UndefinedStatistic("nessun oggetto annotato: la mAP@.50 non è definita")
    empty = np.zeros(0)
    aps = []
    for label in classes:
        scores = np.concatenate([image.scores.get(label, empty) for image in images])
        hits = np.concatenate([image.true_positive.get(label, empty.astype(bool)) for image in images])
        hits = hits[np.argsort(-scores, kind="mergesort")]
        tp = np.cumsum(hits)
        fp = np.cumsum(~hits)
        recall = tp / totals[label]
        precision = tp / (tp + fp + np.spacing(1))
        precision = np.maximum.accumulate(precision[::-1])[::-1]
        index = np.searchsorted(recall, RECALL_POINTS, side="left")
        found = index < len(precision)
        points = np.zeros(len(RECALL_POINTS))
        points[found] = precision[index[found]]
        aps.append(points.mean())
    return float(np.mean(aps))


def bootstrap(
    statistic: Callable[..., float],
    sizes: Sequence[int],
    resamples: int = 1000,
    seed: int = 0,
    level: float = 0.95,
) -> Interval:
    """Intervallo bootstrap percentile di una statistica calcolata su insiemi di immagini.

    Ogni insieme si ricampiona con ripetizione, in modo indipendente dagli altri. Un
    ricampionamento su cui la statistica solleva :class:`UndefinedStatistic` (per esempio
    nessun oggetto annotato) è contato in ``undefined`` e non entra nei percentili.

    Args:
        statistic: Riceve, per ogni insieme, gli indici delle immagini (con ripetizioni) e
            restituisce il valore.
        sizes: Numero di immagini di ogni insieme originale.
        resamples: Numero di ricampionamenti.
        seed: Seme del generatore, per la riproducibilità (RNF1).
        level: Livello di confidenza.

    Returns:
        L'intervallo.

    Raises:
        UndefinedStatistic: Se la statistica non è definita sugli insiemi originali o su
            nessun ricampionamento.
        ValueError: Se i parametri non sono validi.
    """
    if not sizes or min(sizes) <= 0 or resamples <= 0 or not 0 < level < 1:
        raise ValueError(f"parametri non validi: sizes={list(sizes)}, resamples={resamples}, level={level}")
    value = statistic(*(np.arange(n) for n in sizes))
    rng = np.random.default_rng(seed)
    values = []
    for _ in range(resamples):
        draw = [rng.integers(0, n, n) for n in sizes]
        try:
            values.append(statistic(*draw))
        except UndefinedStatistic:
            continue  # contato in Interval.undefined e scritto nei risultati
    if not values:
        raise UndefinedStatistic("la statistica non è definita su nessun ricampionamento")
    alpha = (1 - level) / 2
    low, high = np.quantile(values, [alpha, 1 - alpha])
    return Interval(value, float(low), float(high), level, len(values), resamples - len(values))


def map50_interval(images: Sequence[ImageMatches], **options) -> Interval:
    """Intervallo della mAP@.50 su un insieme di immagini.

    Args:
        images: Abbinamenti per immagine.
        **options: ``resamples``, ``seed`` e ``level`` di :func:`bootstrap`.

    Returns:
        L'intervallo.
    """
    return bootstrap(lambda idx: ap50([images[i] for i in idx]), [len(images)], **options)


def paired_drop_interval(
    clean: Mapping[str, ImageMatches], perturbed: Mapping[str, ImageMatches], **options
) -> Interval:
    """Intervallo del calo relativo della mAP@.50, con bootstrap appaiato.

    Ogni ricampionamento prende le stesse immagini, per ``image_id``, nelle due condizioni: serve
    per le perturbazioni sintetiche e per le coppie di ACDC.

    Args:
        clean: Abbinamenti della condizione di riferimento, per ``image_id``.
        perturbed: Abbinamenti della condizione avversa, per ``image_id``.
        **options: ``resamples``, ``seed`` e ``level`` di :func:`bootstrap`.

    Returns:
        L'intervallo di ``(clean - perturbed) / clean``.

    Raises:
        ValueError: Se le due condizioni non hanno le stesse immagini.
    """
    if clean.keys() != perturbed.keys():
        raise ValueError(f"immagini diverse nelle due condizioni: {len(clean.keys() ^ perturbed.keys())} non appaiate")
    ids = sorted(clean)

    def drop(idx: np.ndarray) -> float:
        reference = ap50([clean[ids[i]] for i in idx])
        if reference == 0:
            raise UndefinedStatistic("mAP@.50 di riferimento nulla: il calo relativo non è definito")
        return (reference - ap50([perturbed[ids[i]] for i in idx])) / reference

    return bootstrap(drop, [len(ids)], **options)


def difference_interval(a: Sequence[ImageMatches], b: Sequence[ImageMatches], **options) -> Interval:
    """Intervallo della differenza di mAP@.50 tra due insiemi di immagini diverse.

    I due insiemi si ricampionano in modo indipendente: serve per i sottoinsiemi di BDD100K e
    per i tipi di luce di ExDark.

    Args:
        a: Abbinamenti del primo insieme.
        b: Abbinamenti del secondo insieme.
        **options: ``resamples``, ``seed`` e ``level`` di :func:`bootstrap`.

    Returns:
        L'intervallo di ``mAP(a) - mAP(b)``.
    """
    return bootstrap(
        lambda ia, ib: ap50([a[i] for i in ia]) - ap50([b[j] for j in ib]), [len(a), len(b)], **options
    )
