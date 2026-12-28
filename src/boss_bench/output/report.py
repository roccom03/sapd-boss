"""Report di robustezza (pattern Builder).

:class:`ReportDirector` legge una serie di risultati (:class:`~boss_bench.schema.ResultSet`) e
guida un :class:`ReportBuilder` passo per passo: metadati, una tabella per metrica, le curve di
degrado per rete, dataset e metrica, le note. :class:`MarkdownReportBuilder` e
:class:`LatexReportBuilder` producono lo stesso report in due formati; le curve sono disegnate
con Matplotlib in file PNG condivisi.

:class:`ReportGenerator` è il generatore che ``boss-bench reproduce`` chiama alla fine: scrive
un report per serie (``output_dir`` degli esperimenti) in ``report_dir/<serie>/``. Ogni numero
viene dai file in ``results/``, e ogni tabella e figura riporta il file da cui viene (RNF6).
"""

from __future__ import annotations

import os
import re
from abc import ABC, abstractmethod
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from boss_bench.schema import MetricResult, ResultSet, RunMetadata, iter_records, validate_record  # noqa: E402

LATEX_DIR = Path("docs/latex")
"""Cartella della relazione, da cui ``report.tex`` viene incluso con ``\\input``."""

COMMAND = "boss-bench report"
"""Comando che rigenera il report dai risultati già calcolati."""


@dataclass(frozen=True)
class RobustnessReport:
    """Il report prodotto.

    Attributes:
        path: File principale del report.
        files: Tutti i file scritti, report e figure.
        sources: File dei risultati da cui vengono i numeri.
    """

    path: Path
    files: list[Path]
    sources: list[str]


class ReportBuilder(ABC):
    """Costruisce un report un pezzo alla volta (ruolo Builder).

    Args:
        directory: Cartella in cui scrivere il report e le figure.
    """

    def __init__(self, directory: Path) -> None:
        self.directory = Path(directory)
        self.figures: list[Path] = []
        self.sources: list[str] = []

    @abstractmethod
    def add_metadata(self, meta: dict[str, Any]) -> None:
        """Aggiunge i metadati della serie.

        Args:
            meta: Coppie nome-valore; un valore lista diventa un elenco.
        """

    @abstractmethod
    def add_table(self, title: str, rows: list[list[str]], source: str) -> None:
        """Aggiunge una tabella.

        Args:
            title: Titolo della tabella.
            rows: Righe di celle già formattate; la prima è l'intestazione.
            source: File dei risultati da cui vengono i numeri.
        """

    def add_degradation_curve(
        self,
        metric: str,
        network: str,
        points: dict[str, list[tuple[int, float]]],
        source: str,
        dataset: str | None = None,
    ) -> None:
        """Disegna le curve di degrado di una rete per una metrica e le aggiunge al report.

        Args:
            metric: Nome della metrica.
            network: Nome della rete.
            points: Per ogni perturbazione, le coppie ``(intensità, valore)``; l'intensità 0 è
                il riferimento pulito.
            source: File dei risultati da cui vengono i numeri.
            dataset: Dataset delle curve; entra nel nome del file e nel titolo, così due
                dataset perturbati della stessa serie non si sovrascrivono.

        Raises:
            FileExistsError: Se questo report ha già scritto una figura con lo stesso nome.
        """
        self.directory.mkdir(parents=True, exist_ok=True)
        parts = [network] if dataset is None else [network, dataset]
        path = self.directory / f"curva_{'_'.join(_slug(p) for p in parts)}_{_slug(metric)}.png"
        if path in self.figures:
            raise FileExistsError(f"figura già scritta in questo report: {path}")
        fig, ax = plt.subplots(figsize=(6, 4))
        for perturbation, values in sorted(points.items()):
            ax.plot([s for s, _ in values], [v for _, v in values], marker="o", label=perturbation)
        ax.set_xlabel("intensità (0 = pulito)")
        ax.set_ylabel(metric)
        ax.set_title(f"{network}: {metric}" if dataset is None else f"{network}, {dataset}: {metric}")
        ax.grid(alpha=0.3)
        ax.legend(fontsize="small")
        fig.tight_layout()
        fig.savefig(path, dpi=150)
        plt.close(fig)
        self.figures.append(path)
        label = network if dataset is None else f"{network} su {dataset}"
        self._add_figure(path, f"{label}, {metric}", source)

    @abstractmethod
    def _add_figure(self, path: Path, caption: str, source: str) -> None:
        """Inserisce nel report una figura già scritta su disco."""

    @abstractmethod
    def add_notes(self, text: str) -> None:
        """Aggiunge un paragrafo di note.

        Args:
            text: Testo semplice.
        """

    @abstractmethod
    def get_report(self) -> RobustnessReport:
        """Scrive il report su disco e lo restituisce.

        Returns:
            Il report, con il file scritto, le figure e le fonti dei numeri.
        """


class MarkdownReportBuilder(ReportBuilder):
    """Report in Markdown (``report.md``)."""

    def __init__(self, directory: Path) -> None:
        super().__init__(directory)
        self.lines: list[str] = ["# Report di robustezza", ""]

    def add_metadata(self, meta: dict[str, Any]) -> None:
        """Aggiunge i metadati come elenco puntato in grassetto.

        Args:
            meta: Coppie nome-valore; un valore lista diventa un elenco annidato.
        """
        for key, value in meta.items():
            if isinstance(value, list):
                self.lines += [f"- **{key}**:", *(f"  - {v}" for v in value)]
            else:
                self.lines.append(f"- **{key}**: {value}")
        self.lines.append("")

    def add_table(self, title: str, rows: list[list[str]], source: str) -> None:
        """Aggiunge una tabella Markdown con il titolo come sezione e la fonte sotto.

        Args:
            title: Titolo della tabella.
            rows: Righe di celle già formattate; la prima è l'intestazione.
            source: File dei risultati da cui vengono i numeri.
        """
        self.sources.append(source)
        self.lines += [f"## {title}", "", "| " + " | ".join(rows[0]) + " |", "|" + "---|" * len(rows[0])]
        self.lines += ["| " + " | ".join(row) + " |" for row in rows[1:]]
        self.lines += ["", f"Fonte: `{source}`", ""]

    def _add_figure(self, path: Path, caption: str, source: str) -> None:
        self.sources.append(source)
        self.lines += [f"![{caption}]({path.name})", "", f"Fonte: `{source}`", ""]

    def add_notes(self, text: str) -> None:
        """Aggiunge la sezione delle note.

        Args:
            text: Testo semplice.
        """
        self.lines += ["## Note", "", text, ""]

    def get_report(self) -> RobustnessReport:
        """Scrive ``report.md`` e lo restituisce con le figure e le fonti.

        Returns:
            Il report scritto.
        """
        self.directory.mkdir(parents=True, exist_ok=True)
        path = self.directory / "report.md"
        path.write_text("\n".join(self.lines), encoding="utf-8", newline="\n")
        return RobustnessReport(path, [path, *self.figures], sorted(set(self.sources)))


class LatexReportBuilder(ReportBuilder):
    """Report in LaTeX (``report.tex``), da includere nella relazione con ``\\input``.

    Args:
        directory: Cartella in cui scrivere il report e le figure.
        graphics_dir: Cartella delle figure vista dal documento che include il report, per
            esempio ``../../results/report/reali`` per la relazione in ``docs/latex``;
            ``None`` se il report si compila nella sua cartella.
    """

    def __init__(self, directory: Path, graphics_dir: str | None = None) -> None:
        super().__init__(directory)
        self.graphics_dir = graphics_dir
        self.lines: list[str] = []

    def add_metadata(self, meta: dict[str, Any]) -> None:
        """Aggiunge i metadati come ``itemize``, con i caratteri speciali protetti.

        Args:
            meta: Coppie nome-valore; un valore lista diventa un elenco separato da virgole.
        """
        self.lines.append(r"\begin{itemize}")
        for key, value in meta.items():
            text = ", ".join(map(str, value)) if isinstance(value, list) else str(value)
            self.lines.append(rf"  \item \textbf{{{_tex(key)}}}: {_tex(text)}")
        self.lines += [r"\end{itemize}", ""]

    def add_table(self, title: str, rows: list[list[str]], source: str) -> None:
        """Aggiunge una tabella ``booktabs`` con la fonte nella didascalia.

        Args:
            title: Titolo della tabella.
            rows: Righe di celle già formattate; la prima è l'intestazione.
            source: File dei risultati da cui vengono i numeri.
        """
        self.sources.append(source)
        self.lines += [
            r"\begin{table}[htbp]",
            r"\centering\small",
            rf"\caption{{{_tex(title)}. Fonte: \texttt{{{_tex(source)}}}}}",
            r"\begin{tabular}{l" + "r" * (len(rows[0]) - 1) + "}",
            r"\toprule",
            " & ".join(_tex(c) for c in rows[0]) + r" \\",
            r"\midrule",
            *(" & ".join(_tex(c) for c in row) + r" \\" for row in rows[1:]),
            r"\bottomrule",
            r"\end{tabular}",
            r"\end{table}",
            "",
        ]

    def _add_figure(self, path: Path, caption: str, source: str) -> None:
        self.sources.append(source)
        self.lines += [
            r"\begin{figure}[htbp]",
            r"\centering",
            rf"\includegraphics[width=0.7\linewidth]{{{self._graphic(path)}}}",
            rf"\caption{{{_tex(caption)}. Fonte: \texttt{{{_tex(source)}}}}}",
            r"\end{figure}",
            "",
        ]

    def _graphic(self, path: Path) -> str:
        """Percorso della figura come lo vede LaTeX."""
        return path.name if self.graphics_dir is None else f"{self.graphics_dir}/{path.name}"

    def add_notes(self, text: str) -> None:
        """Aggiunge le note come paragrafo, con i caratteri speciali protetti.

        Args:
            text: Testo semplice.
        """
        self.lines += [_tex(text), ""]

    def get_report(self) -> RobustnessReport:
        """Scrive ``report.tex`` e lo restituisce con le figure e le fonti.

        Returns:
            Il report scritto.
        """
        self.directory.mkdir(parents=True, exist_ok=True)
        path = self.directory / "report.tex"
        path.write_text("\n".join(self.lines), encoding="utf-8", newline="\n")
        return RobustnessReport(path, [path, *self.figures], sorted(set(self.sources)))


@dataclass
class ReportDirector:
    """Guida un :class:`ReportBuilder` nella costruzione del report di una serie (ruolo Director).

    Attributes:
        builder: Il costruttore da usare.
        extra_meta: Metadati della serie da mettere in testa, per esempio i commit.
    """

    builder: ReportBuilder
    extra_meta: dict[str, Any] = field(default_factory=dict)

    def construct(self, results: ResultSet, source: str) -> RobustnessReport:
        """Costruisce il report di una serie di risultati.

        Args:
            results: Le esecuzioni della serie, con le metriche.
            source: Cartella o file dei risultati, scritto accanto a ogni tabella e figura.

        Returns:
            Il report scritto su disco.
        """
        runs = results.metadata()["runs"]
        self.builder.add_metadata(
            {
                **self.extra_meta,
                "Schema": results.metadata()["schema"],
                "Reti": sorted({m["network"] for m in runs.values()}),
                "Dataset": sorted({f"{m['dataset']} ({m['dataset_version']})" for m in runs.values()}),
            }
        )
        rows = results.metric_table()
        networks = sorted({r["network"] for r in rows})
        for metric in sorted({r["metric"] for r in rows}):
            values = {(_dataset(r), r["condition"], r["network"]): r["value"] for r in rows if r["metric"] == metric}
            keys = sorted({(d, c) for d, c, _ in values}, key=lambda k: (k[0], k[1] != "clean", k[1]))
            table = [["dataset", "condizione", *networks]]
            for dataset, condition in keys:
                cells = [_fmt(values.get((dataset, condition, n))) for n in networks]
                table.append([dataset, condition, *cells])
            self.builder.add_table(metric, table, source)
        curves: dict[tuple[str, str, str], dict[str, list[tuple[int, float]]]] = {}
        for curve in results.curves():
            key = (curve["network"], _dataset(curve), curve["metric"])
            curves.setdefault(key, {})[curve["perturbation"]] = curve["points"]
        for (network, dataset, metric), points in sorted(curves.items()):
            self.builder.add_degradation_curve(metric, network, points, source, dataset=dataset)
        self.builder.add_notes(
            "Valori calcolati dal banco sui file della serie indicati come fonte; una cella vuota "
            "indica una condizione non misurata per quella rete. Nelle curve l'intensità 0 è il "
            f"riferimento pulito. Il report si rigenera con: {COMMAND}"
        )
        return self.builder.get_report()


class ReportGenerator:
    """Generatore del report per ``boss-bench reproduce`` e ``boss-bench report``.

    Args:
        root: Radice del repository: i percorsi del registro sono relativi a essa.
    """

    def __init__(self, root: Path) -> None:
        self.root = Path(root)

    def generate(self, records: Sequence[Any], results_dir: Path, report_dir: Path) -> list[Path]:
        """Scrive un report in Markdown e uno in LaTeX per ogni serie di esecuzioni.

        Una serie è la cartella dei file dei risultati. Se il file completo di un'esecuzione
        manca (non è in git), si usa il ``*.metriche.jsonl`` accanto, che ha le stesse metriche.
        In ``report.tex`` le figure sono indicate come le vede la relazione in ``docs/latex``.

        Args:
            records: Le esecuzioni (:class:`~boss_bench.application.commands.RunRecord`).
            results_dir: Cartella dei risultati; ogni serie deve stare dentro di essa.
            report_dir: Cartella del report.

        Returns:
            I file scritti.

        Raises:
            FileNotFoundError: Se di un'esecuzione non c'è né il file completo né quello delle
                metriche.
        """
        results_dir = Path(results_dir).resolve()
        series: dict[Path, ResultSet] = {}
        commits: dict[Path, set[str]] = {}
        for record in records:
            path = self.root / record.results_path
            if not path.is_file():
                path = path.with_name(path.stem + ".metriche.jsonl")
            if not path.is_file():
                raise FileNotFoundError(f"risultati di {record.run_id} non trovati: {self.root / record.results_path}")
            folder = path.parent.resolve()
            series.setdefault(folder, ResultSet()).extend(read_metrics(path))
            commits.setdefault(folder, set()).add(record.commit)
        written: list[Path] = []
        for folder, results in series.items():
            name = folder.relative_to(results_dir).as_posix()
            source = folder.relative_to(self.root.resolve()).as_posix()
            meta = {"Serie": name, "Commit": sorted(commits[folder])}
            directory = Path(report_dir) / name
            from_latex = Path(os.path.relpath(directory.resolve(), (self.root / LATEX_DIR).resolve())).as_posix()
            for builder in (MarkdownReportBuilder(directory), LatexReportBuilder(directory, from_latex)):
                report = ReportDirector(builder, meta).construct(results, source)
                written += [f for f in report.files if f not in written]
        return written


def read_metrics(path: Path) -> ResultSet:
    """Legge da un file dei risultati solo esecuzioni e metriche, validandole (RNF5).

    I rilevamenti non servono al report: saltarli evita di validare centinaia di migliaia di
    riquadri (il file più grande richiederebbe quasi tre minuti).

    Args:
        path: File JSON Lines completo o ``*.metriche.jsonl``.

    Returns:
        Le esecuzioni e le metriche del file.
    """
    results = ResultSet()
    for number, record in iter_records(path):
        if record["record"] == "prediction":
            continue
        validate_record(record, line=number, path=path)
        if record["record"] == "run":
            results.add_run(RunMetadata.from_dict({k: v for k, v in record.items() if k not in ("schema", "record")}))
        else:
            result = MetricResult(record["name"], record["library"], record["value"])
            results.add_metric(record["run_id"], record["perturbations"], result)
    return results


def _dataset(row: dict[str, Any]) -> str:
    """Nome del dataset di una riga: la parte del ``run_id`` dopo ``rete__``, che distingue
    anche i sottoinsiemi dello stesso dataset (per esempio ``bdd100k_rainy``)."""
    return row["run_id"].split("__", 1)[-1]


def _fmt(value: float | None) -> str:
    """Formatta un valore di metrica con tre decimali; vuoto se manca."""
    return "" if value is None else f"{value:.3f}"


def _slug(text: str) -> str:
    """Riduce un nome a caratteri sicuri per un nome di file."""
    return re.sub(r"[^A-Za-z0-9]+", "_", text).strip("_")


def _tex(text: str) -> str:
    """Protegge i caratteri speciali di LaTeX."""
    special = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
               "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(special.get(c, c) for c in str(text))
