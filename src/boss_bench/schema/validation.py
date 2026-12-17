"""Validazione dei record e dei file ``boss.perception/0.1`` (RNF5, RNF8).

La validazione avviene in due passi:

1. il JSON Schema (:func:`load_schema`) controlla campi obbligatori, campi non previsti e tipi;
2. i controlli che il JSON Schema non può esprimere: coordinate ordinate (``x1 <= x2``,
   ``y1 <= y2``), numeri finiti e, a livello di file, ``run_id`` dichiarati una sola volta e
   prima dei record che li usano, senza record duplicati.

Ogni errore è una :class:`~boss_bench.schema.errors.SchemaValidationError` che indica file,
riga e campo.
"""

from __future__ import annotations

import json
import math
from functools import cache
from importlib import resources
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, ValidationError, validators
from jsonschema.exceptions import best_match

from boss_bench.schema.errors import SchemaValidationError

SCHEMA_FILE = "boss_perception_0_1.schema.json"
"""Nome del file del JSON Schema, incluso nel pacchetto ``boss_bench.schema``."""

_TYPE_NAMES = {
    "object": "oggetto",
    "array": "lista",
    "string": "testo",
    "integer": "intero",
    "number": "numero",
    "boolean": "booleano",
    "null": "null",
}


def _json_type(value: Any) -> str:
    if isinstance(value, bool):
        return "booleano"
    if isinstance(value, int):
        return "intero"
    if isinstance(value, float):
        return "numero"
    if isinstance(value, str):
        return "testo"
    if isinstance(value, (list, tuple)):
        return "lista"
    if isinstance(value, dict):
        return "oggetto"
    if value is None:
        return "null"
    return type(value).__name__


def _is_strict_integer(checker: Any, instance: Any) -> bool:
    # Il JSON Schema accetta 3.0 come intero; il formato no: un'intensità o un seme
    # scritti come numero decimale sono un errore, non vengono convertiti.
    return isinstance(instance, int) and not isinstance(instance, bool)


_StrictValidator = validators.extend(
    Draft202012Validator,
    type_checker=Draft202012Validator.TYPE_CHECKER.redefine("integer", _is_strict_integer),
)


@cache
def load_schema() -> dict[str, Any]:
    """Carica il JSON Schema del formato ``boss.perception/0.1``.

    Returns:
        Lo schema come dizionario (draft 2020-12).
    """
    text = resources.files("boss_bench.schema").joinpath(SCHEMA_FILE).read_text("utf-8")
    schema = json.loads(text)
    Draft202012Validator.check_schema(schema)
    return schema


@cache
def _validator() -> Any:
    return _StrictValidator(load_schema())


def _field_path(parts: Any) -> str | None:
    text = ""
    for part in parts:
        if isinstance(part, int):
            text += f"[{part}]"
        else:
            text += f".{part}" if text else str(part)
    return text or None


def _join(base: str | None, name: str) -> str:
    return f"{base}.{name}" if base else name


def _translate(error: ValidationError) -> SchemaValidationError:
    """Converte un errore di ``jsonschema`` in un messaggio in italiano con il campo."""
    where = _field_path(error.absolute_path)
    kind = error.validator
    value = error.instance
    if kind == "required":
        missing = [k for k in error.validator_value if k not in value]
        return SchemaValidationError(
            "campo obbligatorio mancante", field=_join(where, missing[0])
        )
    if kind == "additionalProperties":
        allowed = set(error.schema.get("properties", {}))
        extra = sorted(k for k in value if k not in allowed)
        if extra:
            return SchemaValidationError("campo non previsto", field=_join(where, extra[0]))
    if kind == "type":
        expected = error.validator_value
        expected = [expected] if isinstance(expected, str) else expected
        names = " o ".join(_TYPE_NAMES.get(t, t) for t in expected)
        return SchemaValidationError(
            f"tipo errato: atteso {names}, trovato {_json_type(value)}", field=where
        )
    if kind == "const":
        return SchemaValidationError(
            f"valore non ammesso {value!r}: atteso {error.validator_value!r}", field=where
        )
    if kind == "enum":
        allowed_values = ", ".join(repr(v) for v in error.validator_value)
        return SchemaValidationError(
            f"valore non ammesso {value!r}: ammessi {allowed_values}", field=where
        )
    if kind in ("minimum", "maximum"):
        side = "minimo" if kind == "minimum" else "massimo"
        return SchemaValidationError(
            f"valore fuori intervallo: {value!r} ({side} {error.validator_value})", field=where
        )
    if kind in ("minLength", "pattern"):
        return SchemaValidationError("il testo non può essere vuoto", field=where)
    if kind in ("minItems", "maxItems"):
        return SchemaValidationError(
            f"numero di elementi errato: {len(value)}", field=where
        )
    if kind == "minProperties":
        return SchemaValidationError("l'oggetto non può essere vuoto", field=where)
    if kind == "propertyNames":
        return SchemaValidationError(f"nome di campo non valido: {value!r}", field=where)
    return SchemaValidationError(error.message, field=where)


def _check_finite(value: Any, where: str | None) -> None:
    if isinstance(value, float) and not math.isfinite(value):
        raise SchemaValidationError(f"valore non finito: {value!r}", field=where)
    if isinstance(value, dict):
        for key, item in value.items():
            _check_finite(item, _join(where, str(key)))
    elif isinstance(value, (list, tuple)):
        for i, item in enumerate(value):
            _check_finite(item, f"{where}[{i}]" if where else f"[{i}]")


def validate_record(
    record: Any, *, line: int | None = None, path: str | Path | None = None
) -> None:
    """Controlla un singolo record rispetto a ``boss.perception/0.1``.

    Args:
        record: Il record letto da una riga del file.
        line: Numero di riga, da riportare nell'errore.
        path: File di provenienza, da riportare nell'errore.

    Raises:
        SchemaValidationError: Al primo problema trovato, con riga e campo.
    """
    if not isinstance(record, dict):
        raise SchemaValidationError(
            f"atteso un oggetto JSON, trovato {_json_type(record)}", line=line, path=path
        )
    error = best_match(_validator().iter_errors(record))
    if error is not None:
        raise _translate(error).located(line=line, path=path)
    try:
        _check_finite(record, None)
        if record["record"] == "prediction":
            for i, det in enumerate(record["detections"]):
                x1, y1, x2, y2 = det["box"]
                if x1 > x2 or y1 > y2:
                    raise SchemaValidationError(
                        f"coordinate non ordinate: serve x1 <= x2 e y1 <= y2, trovato {det['box']}",
                        field=f"detections[{i}].box",
                    )
    except SchemaValidationError as err:
        raise err.located(line=line, path=path) from err


def validate_file(path: str | Path) -> int:
    """Controlla un intero file JSON Lines ``boss.perception/0.1``.

    Oltre a ogni record, controlla la coerenza del file: almeno un record, ogni ``run_id``
    dichiarato da un record ``run`` una sola volta e prima dei record che lo usano, nessun
    rilevamento o metrica ripetuti per la stessa condizione.

    Args:
        path: File da controllare.

    Returns:
        Il numero di record validi letti.

    Raises:
        FileNotFoundError: Se il file non esiste.
        SchemaValidationError: Al primo problema trovato, con file, riga e campo.
    """
    # Import locale: result_set usa a sua volta validate_record.
    from boss_bench.schema.result_set import ResultSet

    return len(ResultSet.from_jsonl(path))
