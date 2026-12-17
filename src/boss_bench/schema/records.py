"""Classi del formato comune ``boss.perception/0.1``.

Le classi :class:`Detection`, :class:`Sample` e :class:`MetricResult` hanno i nomi e i campi dei
diagrammi del capitolo Design Pattern (``docs/latex/figure/src/``). :class:`RunMetadata` raccoglie
i metadati di un'esecuzione richiesti da RNF3 e RNF6.

Ogni classe controlla i propri campi alla costruzione: un valore non valido solleva
:class:`~boss_bench.schema.errors.SchemaValidationError`, mai una correzione silenziosa (RNF8).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field, fields
from typing import Any

import numpy as np

from boss_bench.schema.errors import SchemaValidationError

SCHEMA_VERSION = "boss.perception/0.1"
"""Valore del campo ``schema`` in ogni record JSON Lines."""

MIN_SEVERITY = 1
"""Intensità minima di una perturbazione."""

MAX_SEVERITY = 5
"""Intensità massima di una perturbazione."""

GROUND_TRUTH_SCORE = 1.0
"""Punteggio convenzionale dei riquadri della verità di riferimento."""


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _require_text(value: Any, name: str) -> str:
    if not isinstance(value, str):
        raise SchemaValidationError(
            f"tipo errato: atteso testo, trovato {type(value).__name__}", field=name
        )
    if not value.strip():
        raise SchemaValidationError("il testo non può essere vuoto", field=name)
    return value


def _require_finite(value: Any, name: str) -> float:
    if not _is_number(value):
        raise SchemaValidationError(
            f"tipo errato: atteso numero, trovato {type(value).__name__}", field=name
        )
    number = float(value)
    if not math.isfinite(number):
        raise SchemaValidationError(f"valore non finito: {value!r}", field=name)
    return number


def _check_keys(data: Any, required: set[str], optional: set[str], cls_name: str) -> None:
    if not isinstance(data, dict):
        raise SchemaValidationError(
            f"{cls_name}: atteso un oggetto, trovato {type(data).__name__}"
        )
    missing = sorted(required - data.keys())
    if missing:
        raise SchemaValidationError("campo obbligatorio mancante", field=missing[0])
    extra = sorted(data.keys() - required - optional)
    if extra:
        raise SchemaValidationError("campo non previsto", field=extra[0])


@dataclass(frozen=True)
class Detection:
    """Un riquadro rilevato da una rete o annotato nella verità di riferimento.

    Le coordinate sono in pixel dell'immagine originale, nell'ordine ``[x1, y1, x2, y2]``
    (angolo in alto a sinistra, angolo in basso a destra). L'etichetta è già nello spazio
    comune delle classi, cioè dopo la ``ClassMap``.

    Per la verità di riferimento il punteggio vale per convenzione
    :data:`GROUND_TRUTH_SCORE` (1.0).

    Attributes:
        box: Coordinate ``(x1, y1, x2, y2)`` con ``x1 <= x2`` e ``y1 <= y2``.
        label: Etichetta comune, non vuota.
        score: Confidenza nell'intervallo ``[0, 1]``.

    Raises:
        SchemaValidationError: Se un campo manca, ha tipo errato o valore fuori intervallo.
    """

    box: tuple[float, float, float, float]
    label: str
    score: float

    def __post_init__(self) -> None:
        box = self.box
        if isinstance(box, np.ndarray):
            box = box.tolist()
        if not isinstance(box, (list, tuple)) or len(box) != 4:
            raise SchemaValidationError(
                "atteso un elenco di quattro coordinate [x1, y1, x2, y2]", field="box"
            )
        coords = tuple(_require_finite(v, f"box[{i}]") for i, v in enumerate(box))
        x1, y1, x2, y2 = coords
        if x1 > x2 or y1 > y2:
            raise SchemaValidationError(
                f"coordinate non ordinate: serve x1 <= x2 e y1 <= y2, trovato {list(coords)}",
                field="box",
            )
        score = _require_finite(self.score, "score")
        if not 0.0 <= score <= 1.0:
            raise SchemaValidationError(
                f"punteggio fuori dall'intervallo [0, 1]: {score}", field="score"
            )
        object.__setattr__(self, "box", coords)
        object.__setattr__(self, "label", _require_text(self.label, "label"))
        object.__setattr__(self, "score", score)

    def to_dict(self) -> dict[str, Any]:
        """Converte il rilevamento nel dizionario del formato JSON Lines.

        Returns:
            Dizionario con le chiavi ``box``, ``label`` e ``score``.
        """
        return {"box": list(self.box), "label": self.label, "score": self.score}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Detection:
        """Costruisce un rilevamento da un dizionario del formato JSON Lines.

        Args:
            data: Dizionario con esattamente le chiavi ``box``, ``label`` e ``score``.

        Returns:
            Il rilevamento validato.

        Raises:
            SchemaValidationError: Se mancano chiavi, ce ne sono di non previste o i valori
                non sono validi.
        """
        _check_keys(data, {"box", "label", "score"}, set(), "Detection")
        return cls(box=data["box"], label=data["label"], score=data["score"])


@dataclass
class Sample:
    """Un'immagine di un dataset con la sua verità di riferimento.

    Il campione vive solo in memoria e non si scrive nel file JSON Lines: le immagini restano
    nel dataset. L'immagine segue la convenzione che si aspettano le perturbazioni
    (``imagecorruptions``) e le reti: ``uint8``, forma ``(H, W, 3)``, canali RGB.

    Attributes:
        image_id: Identificativo dell'immagine nel dataset, non vuoto.
        image: Immagine ``uint8`` di forma ``(H, W, 3)``, in RGB.
        ground_truth: Riquadri annotati, con :data:`GROUND_TRUTH_SCORE` come punteggio.

    Raises:
        SchemaValidationError: Se l'immagine non ha tipo o forma attesi o la verità di
            riferimento contiene oggetti che non sono :class:`Detection`.
    """

    image_id: str
    image: np.ndarray
    ground_truth: list[Detection] = field(default_factory=list)

    def __post_init__(self) -> None:
        _require_text(self.image_id, "image_id")
        if not isinstance(self.image, np.ndarray):
            raise SchemaValidationError(
                f"tipo errato: atteso numpy.ndarray, trovato {type(self.image).__name__}",
                field="image",
            )
        if self.image.dtype != np.uint8:
            raise SchemaValidationError(
                f"tipo dei pixel errato: atteso uint8, trovato {self.image.dtype}", field="image"
            )
        if self.image.ndim != 3 or self.image.shape[2] != 3:
            raise SchemaValidationError(
                f"forma errata: attesa (H, W, 3), trovata {self.image.shape}", field="image"
            )
        if self.image.shape[0] == 0 or self.image.shape[1] == 0:
            raise SchemaValidationError(
                f"immagine vuota: forma {self.image.shape}", field="image"
            )
        if not isinstance(self.ground_truth, list):
            raise SchemaValidationError(
                f"tipo errato: attesa una lista, trovato {type(self.ground_truth).__name__}",
                field="ground_truth",
            )
        for i, det in enumerate(self.ground_truth):
            if not isinstance(det, Detection):
                raise SchemaValidationError(
                    f"atteso Detection, trovato {type(det).__name__}",
                    field=f"ground_truth[{i}]",
                )


@dataclass(frozen=True)
class MetricResult:
    """Valore di una metrica, con nome esatto e libreria che l'ha calcolata (RNF2).

    Attributes:
        name: Nome esatto della metrica, per esempio ``mAP@.50`` o ``mAP@[.5:.95]``.
        library: Libreria che l'ha calcolata, per esempio ``torchmetrics`` o ``boss``.
        value: Valore numerico finito. NaN e infiniti sono rifiutati: una metrica che non si
            può calcolare deve sollevare un errore, non restituire un valore speciale.

    Raises:
        SchemaValidationError: Se un campo è vuoto o il valore non è un numero finito.
    """

    name: str
    library: str
    value: float

    def __post_init__(self) -> None:
        object.__setattr__(self, "name", _require_text(self.name, "name"))
        object.__setattr__(self, "library", _require_text(self.library, "library"))
        object.__setattr__(self, "value", _require_finite(self.value, "value"))

    def to_dict(self) -> dict[str, Any]:
        """Converte il risultato nel dizionario del formato JSON Lines.

        Returns:
            Dizionario con le chiavi ``name``, ``library`` e ``value``.
        """
        return {"name": self.name, "library": self.library, "value": self.value}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> MetricResult:
        """Costruisce un risultato da un dizionario.

        Args:
            data: Dizionario con esattamente le chiavi ``name``, ``library`` e ``value``.

        Returns:
            Il risultato validato.

        Raises:
            SchemaValidationError: Se mancano chiavi, ce ne sono di non previste o i valori
                non sono validi.
        """
        _check_keys(data, {"name", "library", "value"}, set(), "MetricResult")
        return cls(name=data["name"], library=data["library"], value=data["value"])


@dataclass(frozen=True)
class RunMetadata:
    """Metadati di un'esecuzione: una rete su un dataset (RNF3, RNF6).

    Tutti i campi sono obbligatori: il banco non scrive risultati se manca anche uno solo di
    questi dati, così ogni numero del report si può ricondurre a rete, dataset, protocollo,
    seme e versione del codice.

    Attributes:
        run_id: Identificativo univoco dell'esecuzione all'interno di un file.
        network: Nome della rete, per esempio ``yolov8n``.
        network_version: Versione o file dei pesi della rete.
        dataset: Nome del dataset, per esempio ``exdark``.
        dataset_version: Versione del dataset.
        dataset_license: Licenza del dataset (RNF6, RNF9).
        input_resolution: Risoluzione d'ingresso della rete, in forma testuale perché le reti
            la gestiscono in modi diversi, per esempio ``640x640 letterbox`` (RNF3).
        runtime: Ambiente di esecuzione, per esempio ``PyTorch 2.15.0 CPU`` (RNF3).
        image_decoding: Come vengono decodificate le immagini, per esempio ``PIL RGB uint8``
            (RNF3).
        warmup_iterations: Numero di inferenze di riscaldamento prima delle misure, ``>= 0``
            (RNF3).
        seed: Seme del generatore casuale, ``>= 0`` (RNF1, RNF6).
        commit: Commit Git del codice che ha prodotto i risultati (RNF6).
        library_versions: Versioni delle librerie usate, da nome a versione; non vuoto (RNF6).

    Raises:
        SchemaValidationError: Se un campo manca, è vuoto o ha tipo errato.
    """

    run_id: str
    network: str
    network_version: str
    dataset: str
    dataset_version: str
    dataset_license: str
    input_resolution: str
    runtime: str
    image_decoding: str
    warmup_iterations: int
    seed: int
    commit: str
    library_versions: dict[str, str]

    _TEXT_FIELDS = (
        "run_id",
        "network",
        "network_version",
        "dataset",
        "dataset_version",
        "dataset_license",
        "input_resolution",
        "runtime",
        "image_decoding",
        "commit",
    )

    def __post_init__(self) -> None:
        for name in self._TEXT_FIELDS:
            _require_text(getattr(self, name), name)
        for name in ("warmup_iterations", "seed"):
            value = getattr(self, name)
            if not _is_int(value):
                raise SchemaValidationError(
                    f"tipo errato: atteso intero, trovato {type(value).__name__}", field=name
                )
            if value < 0:
                raise SchemaValidationError(f"valore negativo: {value}", field=name)
        versions = self.library_versions
        if not isinstance(versions, dict):
            raise SchemaValidationError(
                f"tipo errato: atteso un dizionario, trovato {type(versions).__name__}",
                field="library_versions",
            )
        if not versions:
            raise SchemaValidationError(
                "serve almeno una libreria con la sua versione", field="library_versions"
            )
        for lib, ver in versions.items():
            _require_text(lib, "library_versions")
            _require_text(ver, f"library_versions.{lib}")
        object.__setattr__(self, "library_versions", dict(versions))

    @classmethod
    def field_names(cls) -> list[str]:
        """Restituisce i nomi dei campi, nell'ordine in cui si scrivono nel file.

        Returns:
            Lista dei nomi dei campi di :class:`RunMetadata`.
        """
        return [f.name for f in fields(cls)]

    def to_dict(self) -> dict[str, Any]:
        """Converte i metadati in un dizionario.

        Returns:
            Dizionario con un campo per ogni attributo.
        """
        data = {name: getattr(self, name) for name in self.field_names()}
        data["library_versions"] = dict(self.library_versions)
        return data

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> RunMetadata:
        """Costruisce i metadati da un dizionario.

        Args:
            data: Dizionario con esattamente i campi di :class:`RunMetadata`.

        Returns:
            I metadati validati.

        Raises:
            SchemaValidationError: Se mancano campi, ce ne sono di non previsti o i valori
                non sono validi.
        """
        _check_keys(data, set(cls.field_names()), set(), "RunMetadata")
        return cls(**{name: data[name] for name in cls.field_names()})


def normalize_perturbations(perturbations: Any) -> tuple[tuple[str, int], ...]:
    """Controlla e normalizza l'elenco delle perturbazioni di una condizione.

    Una condizione è l'elenco ordinato delle perturbazioni applicate, nell'ordine di
    composizione del Decorator. L'elenco vuoto è il riferimento pulito.

    Args:
        perturbations: Sequenza di dizionari ``{"name": str, "severity": int}`` o di coppie
            ``(name, severity)``, con intensità tra :data:`MIN_SEVERITY` e
            :data:`MAX_SEVERITY`.

    Returns:
        Tupla di coppie ``(name, severity)``.

    Raises:
        SchemaValidationError: Se l'elenco o uno dei suoi elementi non è valido.
    """
    if not isinstance(perturbations, (list, tuple)):
        raise SchemaValidationError(
            f"tipo errato: attesa una lista, trovato {type(perturbations).__name__}",
            field="perturbations",
        )
    result = []
    for i, item in enumerate(perturbations):
        where = f"perturbations[{i}]"
        if isinstance(item, dict):
            try:
                _check_keys(item, {"name", "severity"}, set(), "perturbazione")
            except SchemaValidationError as err:
                raise err.located(field_prefix=where) from err
            name, severity = item["name"], item["severity"]
        elif isinstance(item, (list, tuple)) and len(item) == 2:
            name, severity = item
        else:
            raise SchemaValidationError(
                "attesa una coppia (name, severity) o un oggetto {name, severity}", field=where
            )
        _require_text(name, f"{where}.name")
        if not _is_int(severity):
            raise SchemaValidationError(
                f"tipo errato: atteso intero, trovato {type(severity).__name__}",
                field=f"{where}.severity",
            )
        if not MIN_SEVERITY <= severity <= MAX_SEVERITY:
            raise SchemaValidationError(
                f"intensità fuori dall'intervallo [{MIN_SEVERITY}, {MAX_SEVERITY}]: {severity}",
                field=f"{where}.severity",
            )
        result.append((name, severity))
    return tuple(result)


def perturbations_to_list(perturbations: tuple[tuple[str, int], ...]) -> list[dict[str, Any]]:
    """Converte una condizione normalizzata nella lista del formato JSON Lines.

    Args:
        perturbations: Tupla di coppie ``(name, severity)``.

    Returns:
        Lista di dizionari ``{"name": ..., "severity": ...}``.
    """
    return [{"name": name, "severity": severity} for name, severity in perturbations]


def condition_label(perturbations: tuple[tuple[str, int], ...]) -> str:
    """Restituisce un'etichetta leggibile della condizione, utile per tabelle e report.

    Args:
        perturbations: Tupla di coppie ``(name, severity)``.

    Returns:
        ``clean`` per il riferimento pulito, altrimenti le perturbazioni nella forma
        ``rain@3+motion_blur@2``.
    """
    if not perturbations:
        return "clean"
    return "+".join(f"{name}@{severity}" for name, severity in perturbations)
