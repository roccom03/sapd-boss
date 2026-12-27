"""Test del report di robustezza (Builder)."""

import json
from pathlib import Path


import pytest

from boss_bench.application import cli
from boss_bench.application.cli import logged_records, main, plan_records
from boss_bench.application.commands import RunRecord
from boss_bench.application.reproduce import read_plan
from boss_bench.output import LatexReportBuilder, MarkdownReportBuilder, ReportDirector, ReportGenerator
from boss_bench.schema import MetricResult, ResultSet, RunMetadata


def serie(rete: str = "yolov8n", dataset: str = "finto_val", rs: ResultSet | None = None) -> ResultSet:
    rs = rs or ResultSet()
    rs.add_run(RunMetadata(
        run_id=f"{rete}__{dataset}", network=rete, network_version="v0", dataset=dataset,
        dataset_version="v0", dataset_license="CC0", input_resolution="640", runtime="cpu",
        image_decoding="PIL RGB uint8", warmup_iterations=0, seed=0, commit="abc1234",
        library_versions={"numpy": "0"},
    ))
    for condizione, valore in [((), 0.6), ((("fog", 1),), 0.5), ((("fog", 3),), 0.3), ((("fog", 1), ("darkness", 1)), 0.2)]:
        rs.add_metric(f"{rete}__{dataset}", condizione, MetricResult("mAP@.50", "torchmetrics", valore))
    return rs


def test_director_costruisce_tabelle_curve_e_fonti(tmp_path):
    report = ReportDirector(MarkdownReportBuilder(tmp_path)).construct(serie(), "results/finti")
    testo = report.path.read_text(encoding="utf-8")
    assert "| finto_val | clean | 0.600 |" in testo
    assert "darkness@1" in testo  # le combinazioni stanno solo in tabella
    assert "Fonte: `results/finti`" in testo
    assert (tmp_path / "curva_yolov8n_finto_val_mAP_50.png").is_file()
    assert report.sources == ["results/finti"]


def test_curve_di_due_dataset_non_si_sovrascrivono(tmp_path):
    """Due dataset perturbati nella stessa serie danno due figure distinte."""
    rs = serie("yolov8n", "coco_val", serie("yolov8n", "homeobjects_val"))
    report = ReportDirector(MarkdownReportBuilder(tmp_path)).construct(rs, "results/finti")
    curve = sorted(p.name for p in report.files if p.suffix == ".png")
    assert curve == ["curva_yolov8n_coco_val_mAP_50.png", "curva_yolov8n_homeobjects_val_mAP_50.png"]
    testo = report.path.read_text(encoding="utf-8")
    assert "yolov8n su coco_val" in testo and "yolov8n su homeobjects_val" in testo


def test_stessa_figura_due_volte_si_ferma(tmp_path):
    builder = MarkdownReportBuilder(tmp_path)
    builder.add_degradation_curve("m", "rete", {"fog": [(0, 1.0), (1, 0.5)]}, "fonte", dataset="d")
    with pytest.raises(FileExistsError, match="già scritta"):
        builder.add_degradation_curve("m", "rete", {"fog": [(0, 1.0), (1, 0.5)]}, "fonte", dataset="d")


def test_latex_protegge_i_caratteri_speciali(tmp_path):
    rs = serie()
    rs.add_metric("yolov8n__finto_val", (), MetricResult("quota_%_&_#", "torchmetrics", 0.1))
    builder = LatexReportBuilder(tmp_path)
    builder.add_notes("costo 5$ ~ 100% {a} \\b ^c")
    report = ReportDirector(builder).construct(rs, "results/finti_1")
    testo = report.path.read_text(encoding="utf-8")
    assert r"finto\_val" in testo and r"\includegraphics" in testo and "\\toprule" in testo
    assert r"quota\_\%\_\&\_\#" in testo and r"results/finti\_1" in testo
    assert r"5\$" in testo and r"100\%" in testo and r"\{a\}" in testo
    assert r"\textasciitilde{}" in testo and r"\textbackslash{}b" in testo and r"\textasciicircum{}c" in testo
    assert "quota_%" not in testo and "5$" not in testo  # nessuna forma non protetta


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
    assert "{../../results/report/finti/curva_yolov8n_finto_val_mAP_50.png}" in tex


def test_report_con_fine_riga_lf_su_ogni_sistema(tmp_path):
    """Markdown e LaTeX escono con fine riga LF anche su Windows, così gli hash coincidono (RNF1, RNF7)."""
    record = scrivi_serie(tmp_path)
    ReportGenerator(tmp_path).generate(record, tmp_path / "results", tmp_path / "results" / "report")
    for nome in ("report.md", "report.tex"):
        assert b"\r" not in (tmp_path / "results/report/finti" / nome).read_bytes()


def test_comando_report_solo_esecuzioni_del_piano(tmp_path, monkeypatch):
    """``boss-bench report`` usa le esecuzioni del registro che appartengono al piano, non le altre."""
    from tests.unit.application.finti import componenti, yaml_esperimento

    record = scrivi_serie(tmp_path)  # yolov8n e faster_rcnn su finto_val: estranee al piano
    serie("finta", "finto").to_jsonl(tmp_path / "results" / "finti" / "finta__finto.metriche.jsonl")
    del_piano = RunRecord("finta__finto", "h", 0, "abc", {}, "results/finti/finta__finto.jsonl")
    (tmp_path / "configs").mkdir()
    yaml_esperimento(tmp_path / "configs", "results/finti", perturbations=[], metrics=[])
    (tmp_path / "configs" / "riproduzione.yaml").write_text(
        "results_dir: results\nreport_dir: results/report\nexperiments:\n  - configs/esperimento.yaml\n", encoding="utf-8"
    )
    prova = RunRecord("finta__finto", "h", 0, "abc", {}, "results/prova-5/finti/finta__finto.jsonl")
    righe = [json.dumps(r.to_dict()) for r in (*record, del_piano, prova, record[0])]
    (tmp_path / "results" / "run_log.jsonl").write_text("\n".join(righe), encoding="utf-8")
    assert [r.run_id for r in logged_records(tmp_path / "results" / "run_log.jsonl")] == [
        "faster_rcnn__finto_val", "finta__finto", "yolov8n__finto_val"]
    piano = read_plan("configs/riproduzione.yaml", tmp_path)
    assert [r.run_id for r in plan_records(piano, tmp_path, componenti())] == ["finta__finto"]

    monkeypatch.setattr(cli.Components, "from_directory", classmethod(lambda cls, root, **kw: componenti()))
    assert main(["report", "--root", str(tmp_path)]) == 0
    testo = (tmp_path / "results" / "report" / "finti" / "report.md").read_text(encoding="utf-8")
    assert "finta" in testo and "yolov8n" not in testo and "faster_rcnn" not in testo


def test_registro_con_righe_senza_protocollo_della_rete(tmp_path):
    """Le righe scritte prima del campo ``detector`` si leggono ancora, con il protocollo vuoto."""
    vecchia = RunRecord("finta__finto", "h", 0, "abc", {}, "results/finti/finta__finto.jsonl").to_dict()
    del vecchia["detector"]
    nuova = RunRecord("altra__finto", "h", 0, "abc", {}, "results/finti/altra__finto.jsonl",
                      detector={"confidence_threshold": 0.001}).to_dict()
    registro = tmp_path / "run_log.jsonl"
    registro.write_text(json.dumps(vecchia) + "\n" + json.dumps(nuova) + "\n", encoding="utf-8")
    letti = logged_records(registro)
    assert [(r.run_id, r.detector) for r in letti] == [
        ("finta__finto", {}), ("altra__finto", {"confidence_threshold": 0.001})]


def test_comando_report_senza_esecuzioni_del_piano(tmp_path):
    from tests.unit.application.finti import componenti, yaml_esperimento

    record = scrivi_serie(tmp_path)
    (tmp_path / "configs").mkdir()
    yaml_esperimento(tmp_path / "configs", "results/finti", perturbations=[], metrics=[])
    (tmp_path / "configs" / "riproduzione.yaml").write_text(
        "results_dir: results\nreport_dir: results/report\nexperiments:\n  - configs/esperimento.yaml\n", encoding="utf-8"
    )
    (tmp_path / "results" / "run_log.jsonl").write_text("\n".join(json.dumps(r.to_dict()) for r in record), encoding="utf-8")
    with pytest.raises(ValueError, match="nessuna esecuzione"):
        plan_records(read_plan("configs/riproduzione.yaml", tmp_path), tmp_path, componenti())
