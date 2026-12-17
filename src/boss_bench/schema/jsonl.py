"""Lettura e scrittura di file JSON Lines in UTF-8, un record per riga.

Le funzioni di questo modulo non conoscono il significato dei record: controllano solo la
codifica e la sintassi. La validazione rispetto a ``boss.perception/0.1`` è in
:mod:`boss_bench.schema.validation`.
"""

from __future__ import annotations

import json
import os
from collections.abc import Iterable, Iterator
from pathlib import Path
from typing import Any

from boss_bench.schema.errors import SchemaValidationError


def _reject_constant(name: str) -> Any:
    raise ValueError(f"valore non ammesso in JSON: {name}")


def _no_duplicate_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"chiave ripetuta: {key!r}")
        result[key] = value
    return result


def iter_records(path: str | Path) -> Iterator[tuple[int, dict[str, Any]]]:
    """Legge un file JSON Lines riga per riga.

    Ogni riga deve essere un oggetto JSON in UTF-8. Righe vuote, ``NaN``, ``Infinity`` e
    chiavi ripetute sono errori, non vengono saltati né corretti (RNF8).

    Args:
        path: File da leggere.

    Yields:
        Coppie ``(numero di riga, record)``, con le righe contate da 1.

    Raises:
        FileNotFoundError: Se il file non esiste.
        SchemaValidationError: Se una riga non è UTF-8 valido, non è JSON valido o non è un
            oggetto.
    """
    path = Path(path)
    with path.open("rb") as handle:
        for number, raw in enumerate(handle, start=1):
            try:
                text = raw.decode("utf-8")
            except UnicodeDecodeError as err:
                raise SchemaValidationError(
                    f"la riga non è UTF-8 valido ({err.reason}, byte {err.start})",
                    line=number,
                    path=path,
                ) from err
            text = text.removesuffix("\n")
            if not text.strip():
                raise SchemaValidationError(
                    "riga vuota: ogni riga deve contenere un record", line=number, path=path
                )
            try:
                record = json.loads(
                    text,
                    parse_constant=_reject_constant,
                    object_pairs_hook=_no_duplicate_keys,
                )
            except ValueError as err:
                raise SchemaValidationError(
                    f"JSON non valido: {err}", line=number, path=path
                ) from err
            if not isinstance(record, dict):
                raise SchemaValidationError(
                    f"atteso un oggetto JSON, trovato {type(record).__name__}",
                    line=number,
                    path=path,
                )
            yield number, record


def dumps_record(record: dict[str, Any]) -> str:
    """Serializza un record su una sola riga JSON, senza ``NaN`` né infiniti.

    Args:
        record: Record da serializzare.

    Returns:
        La riga JSON, senza carattere di fine riga. I caratteri non ASCII restano tali
        (il file è UTF-8).

    Raises:
        SchemaValidationError: Se il record contiene valori non rappresentabili in JSON.
    """
    try:
        return json.dumps(record, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
    except (TypeError, ValueError) as err:
        raise SchemaValidationError(f"record non serializzabile in JSON: {err}") from err


def write_records(path: str | Path, records: Iterable[dict[str, Any]]) -> int:
    """Scrive i record in un file JSON Lines UTF-8, un record per riga.

    Il file viene scritto prima in un file temporaneo accanto alla destinazione e poi
    rinominato: se un record non è serializzabile la destinazione non viene toccata.

    Args:
        path: File di destinazione; viene sovrascritto se esiste.
        records: Record da scrivere, nell'ordine.

    Returns:
        Il numero di record scritti.

    Raises:
        SchemaValidationError: Se un record non è serializzabile; il messaggio indica la riga.
    """
    path = Path(path)
    tmp = path.with_name(path.name + ".tmp")
    count = 0
    try:
        with tmp.open("w", encoding="utf-8", newline="\n") as handle:
            for count, record in enumerate(records, start=1):
                try:
                    line = dumps_record(record)
                except SchemaValidationError as err:
                    raise err.located(line=count, path=path) from err
                handle.write(line + "\n")
        os.replace(tmp, path)
    finally:
        tmp.unlink(missing_ok=True)
    return count
