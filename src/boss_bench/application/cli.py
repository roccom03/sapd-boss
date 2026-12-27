"""Comando unico del banco (RNF7).

* ``boss-bench run <esperimenti.yaml>`` esegue gli esperimenti di un file;
* ``boss-bench reproduce [piano.yaml]`` rigenera tutto: pesi, controllo dei dati,
  esperimenti del piano e report (:func:`~boss_bench.application.reproduce.reproduce`);
* ``boss-bench report [piano.yaml]`` rigenera solo il report dalle esecuzioni del registro
  che appartengono al piano.

I percorsi relativi passati ai comandi (file YAML, ``--log``) sono relativi a ``--root``.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections.abc import Sequence
from pathlib import Path

from boss_bench.application.commands import BatchRunner, Components, RunLog, RunRecord
from boss_bench.application.loader import ConfigLoader
from boss_bench.application.reproduce import (
    DEFAULT_PLAN,
    RUN_LOG_NAME,
    ReportGenerator,
    ReproductionPlan,
    read_plan,
    reproduce,
)
from boss_bench.output import ReportGenerator as OutputReportGenerator


def build_parser() -> argparse.ArgumentParser:
    """Costruisce il parser della riga di comando.

    Returns:
        Il parser, con i comandi ``run``, ``reproduce`` e ``report``.
    """
    parser = argparse.ArgumentParser(
        prog="boss-bench",
        description="Banco di prova del degrado delle reti di rilevamento (progetto BOSS, SAPD).",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="esegue gli esperimenti di un file YAML")
    run.add_argument("config", type=Path, help="file YAML degli esperimenti, relativo a --root, per esempio configs/experiments/esempio_exdark.yaml")
    run.add_argument("--root", type=Path, default=Path.cwd(), help="radice del repository (predefinita: cartella corrente)")
    run.add_argument(
        "--log", type=Path,
        help=f"registro delle esecuzioni, relativo a --root (predefinito: <output_dir>/{RUN_LOG_NAME}); "
        f"per aggiornare i risultati del piano usare results/{RUN_LOG_NAME}",
    )
    again = commands.add_parser("reproduce", help="rigenera pesi, esperimenti e report con un solo comando")
    again.add_argument("plan", type=Path, nargs="?", default=DEFAULT_PLAN, help=f"piano di riproduzione (predefinito: {DEFAULT_PLAN})")
    again.add_argument("--root", type=Path, default=Path.cwd(), help="radice del repository (predefinita: cartella corrente)")
    again.add_argument("--max-images", type=int, help="prova ridotta: solo le prime N immagini, risultati in <results_dir>/prova-N/")
    again.add_argument("--device", help="dispositivo PyTorch per tutti gli esperimenti, per esempio cuda")
    again.add_argument("--skip-report", action="store_true", help="si ferma dopo gli esperimenti, senza generare il report")
    report = commands.add_parser("report", help="rigenera il report dalle esecuzioni del registro, senza rieseguirle")
    report.add_argument("plan", type=Path, nargs="?", default=DEFAULT_PLAN, help=f"piano di riproduzione (predefinito: {DEFAULT_PLAN})")
    report.add_argument("--root", type=Path, default=Path.cwd(), help="radice del repository (predefinita: cartella corrente)")
    return parser


def _inside(path: Path, root: Path) -> Path:
    """Rende ``path`` assoluto rispetto a ``root`` se è relativo."""
    return path if path.is_absolute() else root / path


def run_experiments(config: Path, root: Path, log: Path | None = None, components: Components | None = None) -> list:
    """Esegue tutti gli esperimenti di un file e li registra.

    Args:
        config: File YAML degli esperimenti; se relativo, relativo a ``root``.
        root: Radice del repository.
        log: Registro delle esecuzioni, se relativo relativo a ``root``; predefinito
            ``<output_dir>/run_log.jsonl`` del primo esperimento. Gli script degli intervalli
            e ``boss-bench report`` leggono ``results/run_log.jsonl``: per aggiornare i
            risultati del piano si passa quel file.
        components: Registri; predefiniti quelli di :meth:`Components.from_directory`.

    Returns:
        I :class:`~boss_bench.application.commands.RunRecord` delle esecuzioni.
    """
    root = Path(root)
    components = components or Components.from_directory(root)
    commands = ConfigLoader(components, root).load(_inside(Path(config), root))
    if log is None:
        log = commands[0].results_path.parent / RUN_LOG_NAME
    else:
        log = _inside(Path(log), root)
    runner = BatchRunner(RunLog(log))
    for command in commands:
        runner.submit(command)
    return runner.run_all()


def report_generator(root: Path) -> ReportGenerator:
    """Restituisce il generatore del report del livello di uscita.

    Args:
        root: Radice del repository.
    """
    return OutputReportGenerator(root)


def plan_records(plan: ReproductionPlan, root: Path, components: Components | None = None) -> list[RunRecord]:
    """Restituisce le esecuzioni del registro che appartengono agli esperimenti del piano.

    Un'esecuzione registrata in ``<results_dir>/run_log.jsonl`` ma estranea al piano, per
    esempio un ``boss-bench run`` di prova, resta fuori dal report.

    Args:
        plan: Piano di riproduzione.
        root: Radice del repository.
        components: Registri; predefiniti quelli di :meth:`Components.from_directory`.

    Returns:
        Le esecuzioni del piano, nell'ordine della loro ultima registrazione.

    Raises:
        ValueError: Se il registro non contiene nessuna esecuzione del piano.
    """
    root = Path(root)
    components = components or Components.from_directory(root)
    loader = ConfigLoader(components, root)
    planned = {command.results_path.resolve() for file in plan.experiments for command in loader.load(file)}
    log = plan.results_dir / RUN_LOG_NAME
    records = [r for r in logged_records(log) if (root / r.results_path).resolve() in planned]
    if not records:
        raise ValueError(f"il registro {log} non contiene nessuna esecuzione degli esperimenti del piano")
    return records


def logged_records(log: Path) -> list[RunRecord]:
    """Legge il registro delle esecuzioni e tiene l'ultima esecuzione di ogni file di risultati.

    Le prove ridotte (cartelle ``prova-N``) restano fuori dal report.

    Args:
        log: File ``run_log.jsonl``.

    Returns:
        Le esecuzioni, nell'ordine della loro ultima registrazione.
    """
    latest: dict[str, RunRecord] = {}
    for line in log.read_text(encoding="utf-8").splitlines():
        if line.strip():
            record = RunRecord(**json.loads(line))
            latest.pop(record.results_path, None)
            latest[record.results_path] = record
    return [r for r in latest.values() if not any(part.startswith("prova-") for part in Path(r.results_path).parts)]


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
            args.plan, root, report_generator=report_generator(root), skip_report=args.skip_report,
            max_images=args.max_images, device=args.device,
        )
        records = list(result.records)
        print(f"registro delle esecuzioni: {result.log_path}")
        for path in result.report_paths:
            print(f"report: {path}")
    elif args.command == "report":
        plan = read_plan(args.plan, root)
        records = plan_records(plan, root)
        for path in report_generator(root).generate(records, plan.results_dir, plan.report_dir):
            print(f"report: {path}")
        return 0
    else:
        records = run_experiments(args.config, root, args.log)
    for record in records:
        print(f"{record.run_id}: {record.results_path} (commit {record.commit[:12]}, configurazione {record.config_hash[:12]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
