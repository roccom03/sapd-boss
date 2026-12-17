"""Comando unico del banco (RNF7): ``boss-bench run <esperimenti.yaml>``."""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from boss_bench.application.commands import BatchRunner, Components, RunLog
from boss_bench.application.loader import ConfigLoader

#: Nome del registro delle esecuzioni nella cartella dei risultati.
RUN_LOG_NAME = "run_log.jsonl"


def build_parser() -> argparse.ArgumentParser:
    """Costruisce il parser della riga di comando."""
    parser = argparse.ArgumentParser(
        prog="boss-bench",
        description="Banco di prova del degrado delle reti di rilevamento (progetto BOSS, SAPD).",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="esegue gli esperimenti di un file YAML")
    run.add_argument("config", type=Path, help="file YAML degli esperimenti, per esempio configs/experiments/esempio.yaml")
    run.add_argument("--root", type=Path, default=Path.cwd(), help="radice del repository (predefinita: cartella corrente)")
    run.add_argument("--log", type=Path, help=f"registro delle esecuzioni (predefinito: <output_dir>/{RUN_LOG_NAME})")
    return parser


def run_experiments(config: Path, root: Path, log: Path | None = None, components: Components | None = None) -> list:
    """Esegue tutti gli esperimenti di un file e li registra.

    Args:
        config: File YAML degli esperimenti.
        root: Radice del repository.
        log: Registro delle esecuzioni; predefinito ``<output_dir>/run_log.jsonl`` del
            primo esperimento.
        components: Registri; predefiniti quelli di :meth:`Components.from_directory`.

    Returns:
        I :class:`~boss_bench.application.commands.RunRecord` delle esecuzioni.
    """
    components = components or Components.from_directory(root)
    commands = ConfigLoader(components, root).load(config)
    if log is None:
        log = commands[0].results_path.parent / RUN_LOG_NAME
    runner = BatchRunner(RunLog(log))
    for command in commands:
        runner.submit(command)
    return runner.run_all()


def main(argv: Sequence[str] | None = None) -> int:
    """Punto d'ingresso di ``boss-bench``.

    Un errore non viene intercettato: interrompe il programma con il suo messaggio (RNF8).

    Args:
        argv: Argomenti; predefiniti quelli della riga di comando.

    Returns:
        Il codice d'uscita, 0 se tutto è andato bene.
    """
    args = build_parser().parse_args(argv)
    root = args.root.resolve()
    records = run_experiments(args.config, root, args.log)
    for record in records:
        print(f"{record.run_id}: {record.results_path} (commit {record.commit[:12]}, configurazione {record.config_hash[:12]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
