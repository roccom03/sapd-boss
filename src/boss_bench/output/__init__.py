"""Livello di uscita: report di robustezza, curve di degrado e intervalli di confidenza."""

from boss_bench.output.bootstrap import (
    ImageMatches,
    Interval,
    UndefinedStatistic,
    ap50,
    bootstrap,
    difference_interval,
    map50_interval,
    match_image,
    paired_drop_interval,
)
from boss_bench.output.report import (
    LatexReportBuilder,
    MarkdownReportBuilder,
    ReportBuilder,
    ReportDirector,
    ReportGenerator,
    RobustnessReport,
)

__all__ = [
    "ImageMatches",
    "Interval",
    "LatexReportBuilder",
    "MarkdownReportBuilder",
    "ReportBuilder",
    "ReportDirector",
    "ReportGenerator",
    "RobustnessReport",
    "UndefinedStatistic",
    "ap50",
    "bootstrap",
    "difference_interval",
    "map50_interval",
    "match_image",
    "paired_drop_interval",
]
