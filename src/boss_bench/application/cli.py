"""Comando unico del banco (RNF7).

* ``boss-bench run <esperimenti.yaml>`` esegue gli esperimenti di un file;
* ``boss-bench reproduce [piano.yaml]`` rigenera tutto: pesi, controllo dei dati,
  esperimenti del piano e report (:func:`~boss_bench.application.reproduce.reproduce`).
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from boss_bench.application.commands import BatchRunner, Components, RunLog
from boss_bench.application.loader import ConfigLoader
from boss_bench.application.reproduce import DEFAULT_PLAN, RUN_LOG_NAME, ReportGenerator, reproduce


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
    again = commands.add_parser("reproduce", help="rigenera pesi, esperimenti e report con un solo comando")
    again.add_argument("plan", type=Path, nargs="?", default=DEFAULT_PLAN, help=f"piano di riproduzione (predefinito: {DEFAULT_PLAN})")
    again.add_argument("--root", type=Path, default=Path.cwd(), help="radice del repository (predefinita: cartella corrente)")
    again.add_argument("--max-images", type=int, help="prova ridotta: solo le prime N immagini, risultati in <results_dir>/prova-N/")
    again.add_argument("--device", help="dispositivo PyTorch per tutti gli esperimenti, per esempio cuda")
    again.add_argument("--skip-report", action="store_true", help="si ferma dopo gli esperimenti, senza generare il report")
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


def report_generator() -> ReportGenerator | None:
    """Restituisce il generatore del report del livello di uscita, se è collegato.

    Returns:
        ``None`` finché il livello di uscita non offre un generatore: in quel caso
        ``reproduce`` si ferma, a meno di ``--skip-report``.
    """
    return None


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
    if args.command == "reproduce":
        result = reproduce(
            args.plan, root, report_generator=report_generator(), skip_report=args.skip_report,
            max_images=args.max_images, device=args.device,
        )
        records = list(result.records)
        print(f"registro delle esecuzioni: {result.log_path}")
        for path in result.report_paths:
            print(f"report: {path}")
    else:
        records = run_experiments(args.config, root, args.log)
    for record in records:
        print(f"{record.run_id}: {record.results_path} (commit {record.commit[:12]}, configurazione {record.config_hash[:12]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
