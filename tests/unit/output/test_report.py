"""Test del report di robustezza (Builder)."""

import json
from pathlib import Path

from boss_bench.application.cli import logged_records, main
from boss_bench.application.commands import RunRecord
from boss_bench.output import LatexReportBuilder, MarkdownReportBuilder, ReportDirector, ReportGenerator
from boss_bench.schema import MetricResult, ResultSet, RunMetadata


def serie(rete: str = "yolov8n") -> ResultSet:
    rs = ResultSet()
    rs.add_run(RunMetadata(
        run_id=f"{rete}__finto_val", network=rete, network_version="v0", dataset="finto",
        dataset_version="v0", dataset_license="CC0", input_resolution="640", runtime="cpu",
        image_decoding="PIL RGB uint8", warmup_iterations=0, seed=0, commit="abc1234",
        library_versions={"numpy": "0"},
    ))
    for condizione, valore in [((), 0.6), ((("fog", 1),), 0.5), ((("fog", 3),), 0.3), ((("fog", 1), ("darkness", 1)), 0.2)]:
        rs.add_metric(f"{rete}__finto_val", condizione, MetricResult("mAP@.50", "torchmetrics", valore))
    return rs


def test_director_costruisce_tabelle_curve_e_fonti(tmp_path):
    report = ReportDirector(MarkdownReportBuilder(tmp_path)).construct(serie(), "results/finti")
    testo = report.path.read_text(encoding="utf-8")
    assert "| finto_val | clean | 0.600 |" in testo
    assert "darkness@1" in testo  # le combinazioni stanno solo in tabella
    assert "Fonte: `results/finti`" in testo
    assert (tmp_path / "curva_yolov8n_mAP_50.png").is_file()
    assert report.sources == ["results/finti"]


def test_latex_protegge_i_caratteri_speciali(tmp_path):
    report = ReportDirector(LatexReportBuilder(tmp_path)).construct(serie(), "results/finti")
    testo = report.path.read_text(encoding="utf-8")
    assert r"finto\_val" in testo and r"\includegraphics" in testo and "\\toprule" in testo


def scrivi_serie(radice: Path) -> list[RunRecord]:
    cartella = radice / "results" / "finti"
    cartella.mkdir(parents=True)
    record = []
    for rete in ("yolov8n", "faster_rcnn"):
        serie(rete).to_jsonl(cartella / f"{rete}__finto_val.metriche.jsonl")
        record.append(RunRecord(f"{rete}__finto_val", "h", 0, "abc", {}, f"results/finti/{rete}__finto_val.jsonl"))
    return record


def test_generate_usa_i_file_delle_metriche_se_manca_il_completo(tmp_path):
    record = scrivi_serie(tmp_path)
    scritti = ReportGenerator(tmp_path).generate(record, tmp_path / "results", tmp_path / "results" / "report")
    nomi = {p.relative_to(tmp_path).as_posix() for p in scritti}
    assert {"results/report/finti/report.md", "results/report/finti/report.tex"} <= nomi
    assert "| finto_val | clean | 0.600 | 0.600 |" in (tmp_path / "results/report/finti/report.md").read_text(encoding="utf-8")
    tex = (tmp_path / "results/report/finti/report.tex").read_text(encoding="utf-8")
    assert "{../../results/report/finti/curva_yolov8n_mAP_50.png}" in tex


def test_report_con_fine_riga_lf_su_ogni_sistema(tmp_path):
    """Markdown e LaTeX escono con fine riga LF anche su Windows, così gli hash coincidono (RNF1, RNF7)."""
    record = scrivi_serie(tmp_path)
    ReportGenerator(tmp_path).generate(record, tmp_path / "results", tmp_path / "results" / "report")
    for nome in ("report.md", "report.tex"):
        assert b"\r" not in (tmp_path / "results/report/finti" / nome).read_bytes()


def test_comando_report_dal_registro(tmp_path):
    record = scrivi_serie(tmp_path)
    (tmp_path / "configs").mkdir()
    (tmp_path / "configs" / "vuoto.yaml").write_text("[]", encoding="utf-8")
    (tmp_path / "configs" / "riproduzione.yaml").write_text(
        "results_dir: results\nreport_dir: results/report\nexperiments:\n  - configs/vuoto.yaml\n", encoding="utf-8"
    )
    prova = RunRecord("yolov8n__finto_val", "h", 0, "abc", {}, "results/prova-5/finti/yolov8n__finto_val.jsonl")
    righe = [json.dumps(r.to_dict()) for r in (*record, prova, record[0])]
    (tmp_path / "results" / "run_log.jsonl").write_text("\n".join(righe), encoding="utf-8")
    assert [r.run_id for r in logged_records(tmp_path / "results" / "run_log.jsonl")] == ["faster_rcnn__finto_val", "yolov8n__finto_val"]
    assert main(["report", "--root", str(tmp_path)]) == 0
    assert (tmp_path / "results" / "report" / "finti" / "report.md").is_file()
