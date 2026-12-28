"""Registri a plug-in di dataset e reti: dal nome nella configurazione all'oggetto (RNF4).

Un dataset o una rete entrano nel banco con una voce di configurazione
(``configs/datasets.yaml``, ``configs/weights.yaml``) e, se il formato è nuovo, con una
classe registrata per nome: il codice del livello applicativo non cambia.
"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Any

import yaml

from boss_bench.data import ClassMap
from boss_bench.data.adapters import (
    AcdcAdapter,
    Bdd100kAdapter,
    CityscapesAdapter,
    CocoAdapter,
    DatasetAdapter,
    ExDarkAdapter,
    FoggyCityscapesAdapter,
    HomeObjectsAdapter,
)
from boss_bench.domain.detectors import DetectorAdapter, TorchvisionDetector, UltralyticsDetector


class UnknownComponentError(LookupError):
    """Nome assente da un registro o da un file di definizioni (RNF8)."""


class PluginRegistry:
    """Associa nomi a fabbriche di oggetti, senza elenchi fissi nel codice.

    Args:
        kind: Che cosa contiene il registro, per i messaggi d'errore (per esempio
            ``adattatore di dataset``).
    """

    def __init__(self, kind: str) -> None:
        self.kind = kind
        self._factories: dict[str, Callable[..., Any]] = {}

    def register(self, name: str, factory: Callable[..., Any]) -> None:
        """Registra una fabbrica (di solito una classe) con un nome.

        Args:
            name: Nome usato nella configurazione.
            factory: Oggetto chiamabile che costruisce il componente.

        Raises:
            ValueError: Se il nome è vuoto, è già registrato o ``factory`` non è chiamabile.
        """
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"nome di {self.kind} non valido: {name!r}")
        if name in self._factories:
            raise ValueError(f"{self.kind} {name!r} già registrato")
        if not callable(factory):
            raise ValueError(f"la fabbrica di {self.kind} {name!r} non è chiamabile")
        self._factories[name] = factory

    def names(self) -> list[str]:
        """Restituisce i nomi registrati, in ordine alfabetico."""
        return sorted(self._factories)

    def get(self, name: str) -> Callable[..., Any]:
        """Restituisce la fabbrica registrata con ``name``.

        Args:
            name: Nome del componente.

        Returns:
            La fabbrica registrata.

        Raises:
            UnknownComponentError: Se il nome non è registrato.
        """
        try:
            return self._factories[name]
        except KeyError:
            raise UnknownComponentError(
                f"{self.kind} {name!r} sconosciuto; registrati: {self.names()}"
            ) from None


def _read_definitions(path: str | Path, what: str) -> dict[str, dict[str, Any]]:
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"file delle {what} non trovato: {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not data:
        raise ValueError(f"{path}: atteso un dizionario non vuoto di {what}")
    for name, entry in data.items():
        if not isinstance(entry, dict):
            raise ValueError(f"{path}: la voce {name!r} deve essere un dizionario")
    return data


class DatasetRegistry:
    """Crea gli adattatori dei dataset dalle definizioni di ``configs/datasets.yaml``.

    Ogni definizione ha un nome (quello usato negli esperimenti), il tipo di adattatore
    (chiave ``adapter``) e i parametri del suo costruttore. I parametri che terminano in
    ``root``, ``dir``, ``annotations`` o ``image_list`` sono percorsi relativi a ``root``.

    Args:
        definitions: Da nome del dataset a ``{"adapter": tipo, ...parametri}``.
        class_map: Tabella delle classi passata a ogni adattatore.
        root: Cartella da cui si risolvono i percorsi relativi.

    Attributes:
        adapters: Registro dei tipi di adattatore; quelli del banco sono già registrati.
    """

    _PATH_KEYS = ("root", "dir", "annotations", "image_list")

    def __init__(self, definitions: Mapping[str, Mapping[str, Any]], class_map: ClassMap, root: str | Path) -> None:
        self.definitions = {name: dict(entry) for name, entry in definitions.items()}
        self.class_map = class_map
        self.root = Path(root)
        self.adapters = PluginRegistry("adattatore di dataset")
        for name, cls in (
            ("coco", CocoAdapter),
            ("homeobjects", HomeObjectsAdapter),
            ("cityscapes", CityscapesAdapter),
            ("foggy_cityscapes", FoggyCityscapesAdapter),
            ("bdd100k", Bdd100kAdapter),
            ("exdark", ExDarkAdapter),
            ("acdc", AcdcAdapter),
        ):
            self.adapters.register(name, cls)

    @classmethod
    def from_file(cls, path: str | Path, class_map: ClassMap, root: str | Path) -> DatasetRegistry:
        """Legge le definizioni da un file YAML.

        Args:
            path: File delle definizioni (``configs/datasets.yaml``).
            class_map: Tabella di corrispondenza delle classi.
            root: Radice del repository, da cui si risolvono le cartelle dei dati.

        Returns:
            Il registro dei dataset.

        Raises:
            FileNotFoundError: Se il file non esiste.
            ValueError: Se il file non è un dizionario di dizionari.
        """
        return cls(_read_definitions(path, "definizioni dei dataset"), class_map, root)

    def names(self) -> list[str]:
        """Restituisce i nomi dei dataset definiti, in ordine alfabetico."""
        return sorted(self.definitions)

    def create(self, name: str, *, max_images: int | None = None) -> DatasetAdapter:
        """Costruisce l'adattatore del dataset ``name``.

        Args:
            name: Nome del dataset nelle definizioni.
            max_images: Se dato, sostituisce quello della definizione.

        Returns:
            L'adattatore pronto all'uso.

        Raises:
            UnknownComponentError: Se il dataset o il suo tipo di adattatore non esistono.
            ValueError: Se la definizione non ha la chiave ``adapter``.
        """
        if name not in self.definitions:
            raise UnknownComponentError(f"dataset {name!r} non definito; definiti: {self.names()}")
        params = dict(self.definitions[name])
        if "adapter" not in params:
            raise ValueError(f"il dataset {name!r} non dichiara la chiave 'adapter'")
        factory = self.adapters.get(params.pop("adapter"))
        for key, value in params.items():
            if key.endswith(self._PATH_KEYS) and isinstance(value, str):
                params[key] = self.root / value
        if max_images is not None:
            params["max_images"] = max_images
        return factory(class_map=self.class_map, **params)


def _torchvision(name: str, entry: dict[str, Any], path: Path, class_map: ClassMap, device: str) -> DetectorAdapter:
    return TorchvisionDetector.from_file(
        entry["architecture"], path, class_map=class_map, sha256=entry["sha256"], network=name, device=device
    )


def _ultralytics(name: str, entry: dict[str, Any], path: Path, class_map: ClassMap, device: str) -> DetectorAdapter:
    return UltralyticsDetector.from_file(path, class_map=class_map, sha256=entry["sha256"], network=name, device=device)


class DetectorRegistry:
    """Crea le reti dalle definizioni di ``configs/weights.yaml``.

    Ogni definizione ha un nome (quello usato negli esperimenti), la libreria (chiave
    ``library``), il file dei pesi in ``weights_dir`` e il suo SHA-256, che si verifica
    sempre (RNF1).

    Args:
        definitions: Da nome della rete a ``{"library", "file", "sha256", ...}``.
        class_map: Tabella delle classi passata a ogni rete.
        weights_dir: Cartella dei file dei pesi.

    Attributes:
        libraries: Registro delle fabbriche per libreria, chiamate con
            ``(nome, definizione, file dei pesi, tabella delle classi, dispositivo)``;
            ``torchvision`` e ``ultralytics`` sono già registrate.
    """

    def __init__(self, definitions: Mapping[str, Mapping[str, Any]], class_map: ClassMap, weights_dir: str | Path) -> None:
        self.definitions = {name: dict(entry) for name, entry in definitions.items()}
        self.class_map = class_map
        self.weights_dir = Path(weights_dir)
        self.libraries = PluginRegistry("libreria di reti")
        self.libraries.register("torchvision", _torchvision)
        self.libraries.register("ultralytics", _ultralytics)

    @classmethod
    def from_file(cls, path: str | Path, class_map: ClassMap, weights_dir: str | Path) -> DetectorRegistry:
        """Legge le definizioni da un file YAML.

        Args:
            path: File delle definizioni (``configs/weights.yaml``).
            class_map: Tabella di corrispondenza delle classi.
            weights_dir: Cartella dei pesi (``weights/``).

        Returns:
            Il registro delle reti.

        Raises:
            FileNotFoundError: Se il file non esiste.
            ValueError: Se il file non è un dizionario di dizionari.
        """
        return cls(_read_definitions(path, "definizioni delle reti"), class_map, weights_dir)

    def names(self) -> list[str]:
        """Restituisce i nomi delle reti definite, in ordine alfabetico."""
        return sorted(self.definitions)

    def create(self, name: str, *, device: str = "cpu") -> DetectorAdapter:
        """Costruisce la rete ``name`` e verifica l'hash dei pesi.

        Args:
            name: Nome della rete nelle definizioni.
            device: Dispositivo PyTorch.

        Returns:
            L'adattatore pronto all'uso.

        Raises:
            UnknownComponentError: Se la rete o la sua libreria non esistono.
            ValueError: Se mancano ``library``, ``file`` o ``sha256``.
            WeightsError: Se il file dei pesi manca o ha un hash diverso.
        """
        if name not in self.definitions:
            raise UnknownComponentError(f"rete {name!r} non definita; definite: {self.names()}")
        entry = self.definitions[name]
        missing = sorted({"library", "file", "sha256"} - set(entry))
        if missing:
            raise ValueError(f"la rete {name!r} non dichiara {missing}")
        factory = self.libraries.get(entry["library"])
        return factory(name, entry, self.weights_dir / entry["file"], self.class_map, device)
