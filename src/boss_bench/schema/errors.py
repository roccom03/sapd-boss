"""Errore di validazione del formato ``boss.perception/0.1``."""

from __future__ import annotations

from pathlib import Path


class SchemaValidationError(ValueError):
    """Dato che non rispetta il formato ``boss.perception/0.1`` (RNF5, RNF8).

    L'errore dice sempre cosa non va e, quando lo sa, in quale file, riga e campo.
    Nessun valore viene corretto o sostituito: chi riceve l'errore deve interrompere
    l'esecuzione o correggere il dato all'origine.

    Attributes:
        message: Descrizione del problema.
        field: Percorso del campo, per esempio ``detections[2].score``; ``None`` se l'errore
            riguarda il record o il file intero.
        line: Numero di riga nel file JSON Lines, contando da 1; ``None`` per oggetti in memoria.
        path: File in cui si trova il dato; ``None`` per oggetti in memoria.
    """

    def __init__(
        self,
        message: str,
        *,
        field: str | None = None,
        line: int | None = None,
        path: str | Path | None = None,
    ) -> None:
        self.message = message
        self.field = field
        self.line = line
        self.path = str(path) if path is not None else None
        super().__init__(self._format())

    def _format(self) -> str:
        parts = []
        if self.path is not None:
            parts.append(self.path)
        if self.line is not None:
            parts.append(f"riga {self.line}")
        if self.field is not None:
            parts.append(f"campo {self.field}")
        prefix = ", ".join(parts)
        return f"{prefix}: {self.message}" if prefix else self.message

    def located(
        self,
        *,
        line: int | None = None,
        path: str | Path | None = None,
        field_prefix: str | None = None,
    ) -> SchemaValidationError:
        """Restituisce una copia dell'errore con la posizione nel file.

        Args:
            line: Numero di riga da indicare, se non già presente.
            path: File da indicare, se non già presente.
            field_prefix: Prefisso da anteporre al campo, per esempio ``detections[0]``.

        Returns:
            Un nuovo errore con lo stesso messaggio e la posizione completa.
        """
        field = self.field
        if field_prefix:
            field = f"{field_prefix}.{field}" if field else field_prefix
        return SchemaValidationError(
            self.message,
            field=field,
            line=self.line if self.line is not None else line,
            path=self.path if self.path is not None else path,
        )
