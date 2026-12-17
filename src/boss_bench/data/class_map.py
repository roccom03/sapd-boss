"""Tabella di corrispondenza tra le classi di ogni dataset o rete e le classi comuni.

Ogni sorgente (un dataset o lo spazio di classi di una rete, per esempio ``coco``) ha un file
YAML in ``configs/class_maps/<sorgente>.yaml``::

    source: coco
    classes:
      person: person      # etichetta della sorgente -> etichetta comune
      giraffe: null       # esclusa in modo esplicito: il riquadro si scarta

Un'etichetta che non compare nel file è un errore (RNF8): la tabella non indovina mai una
classe e non sostituisce valori mancanti.
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path

import yaml


class UnmappedClassError(LookupError):
    """Etichetta o sorgente assente dalla tabella delle classi (RNF8).

    Attributes:
        source: Sorgente cercata, per esempio ``coco``.
        label: Etichetta cercata; ``None`` se manca l'intera sorgente.
    """

    def __init__(self, source: str, label: str | None = None) -> None:
        self.source = source
        self.label = label
        if label is None:
            message = f"nessuna tabella delle classi per la sorgente {source!r}"
        else:
            message = f"classe {label!r} della sorgente {source!r} non presente nella tabella"
        super().__init__(message)


class ClassMap:
    """Corrispondenza tra le etichette di ogni sorgente e le etichette comuni.

    Args:
        tables: Da nome della sorgente a tabella ``{etichetta: etichetta comune o None}``.
            ``None`` indica una classe esclusa in modo esplicito.

    Raises:
        ValueError: Se una tabella è vuota o contiene etichette non testuali.
    """

    def __init__(self, tables: Mapping[str, Mapping[str, str | None]]) -> None:
        self._tables: dict[str, dict[str, str | None]] = {}
        for source, table in tables.items():
            self._tables[source] = self._check_table(source, table)

    @staticmethod
    def _check_table(source: str, table: Mapping[str, str | None]) -> dict[str, str | None]:
        if not isinstance(source, str) or not source.strip():
            raise ValueError(f"nome di sorgente non valido: {source!r}")
        if not isinstance(table, Mapping) or not table:
            raise ValueError(f"tabella delle classi vuota o non valida per {source!r}")
        checked: dict[str, str | None] = {}
        for label, common in table.items():
            if not isinstance(label, str) or not label.strip():
                raise ValueError(f"{source}: etichetta non valida {label!r}")
            if common is not None and (not isinstance(common, str) or not common.strip()):
                raise ValueError(
                    f"{source}: etichetta comune non valida {common!r} per {label!r} "
                    "(usare null per escludere la classe)"
                )
            checked[label] = common
        return checked

    @classmethod
    def from_directory(cls, directory: str | Path) -> ClassMap:
        """Carica tutte le tabelle ``*.yaml`` di una cartella.

        Args:
            directory: Cartella con un file YAML per sorgente, per esempio
                ``configs/class_maps``.

        Returns:
            La tabella con tutte le sorgenti trovate.

        Raises:
            FileNotFoundError: Se la cartella non esiste o non contiene file YAML.
            ValueError: Se un file non ha la struttura attesa o il campo ``source`` non
                coincide con il nome del file.
        """
        directory = Path(directory)
        if not directory.is_dir():
            raise FileNotFoundError(f"cartella delle tabelle delle classi non trovata: {directory}")
        files = sorted(directory.glob("*.yaml"))
        if not files:
            raise FileNotFoundError(f"nessuna tabella delle classi (*.yaml) in {directory}")
        tables: dict[str, Mapping[str, str | None]] = {}
        for path in files:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict) or set(data) != {"source", "classes"}:
                raise ValueError(f"{path}: attese esattamente le chiavi 'source' e 'classes'")
            if data["source"] != path.stem:
                raise ValueError(
                    f"{path}: il campo source ({data['source']!r}) deve coincidere con il nome "
                    f"del file ({path.stem!r})"
                )
            tables[path.stem] = data["classes"]
        return cls(tables)

    @property
    def sources(self) -> tuple[str, ...]:
        """Sorgenti disponibili, in ordine alfabetico."""
        return tuple(sorted(self._tables))

    def labels(self, source: str) -> tuple[str, ...]:
        """Etichette della sorgente presenti nella tabella, incluse quelle escluse.

        Args:
            source: Nome della sorgente.

        Returns:
            Le etichette nell'ordine del file.

        Raises:
            UnmappedClassError: Se la sorgente non ha una tabella.
        """
        return tuple(self._table(source))

    def to_common(self, source: str, label: str) -> str | None:
        """Converte un'etichetta della sorgente nell'etichetta comune.

        Args:
            source: Nome della sorgente, per esempio ``coco`` o ``exdark``.
            label: Etichetta nella sorgente.

        Returns:
            L'etichetta comune, oppure ``None`` se la tabella esclude la classe in modo
            esplicito: in quel caso il riquadro va scartato.

        Raises:
            UnmappedClassError: Se la sorgente non ha una tabella o l'etichetta non vi compare.
        """
        table = self._table(source)
        if label not in table:
            raise UnmappedClassError(source, label)
        return table[label]

    def _table(self, source: str) -> dict[str, str | None]:
        if source not in self._tables:
            raise UnmappedClassError(source)
        return self._tables[source]
