"""Test della misura del costo (RNF10): configurazione, latenze, memoria e processo isolato."""

import json
import os

import pytest
import torch

from boss_bench.application import BatchRunner, Command, Pipeline, RunExperiment, RunLog, RunRecord
from boss_bench.application.commands import peak_memory_mb
from boss_bench.application.environment import processor_name
from boss_bench.application.config import ConfigError, ExperimentConfig, parse_experiments
from boss_bench.application.pipeline import latency_summary
from boss_bench.domain.detectors import COST_STAGES
from boss_bench.schema import ResultSet, validate_file

from .finti import RADICE, componenti

BASE = {"seed": 0, "networks": ["finta"], "datasets": ["finto"]}


def _config(tmp_path, **campi):
    campi.setdefault("network", "finta_misurata")
    return ExperimentConfig(
        dataset="finto", perturbations=(), seed=7, metrics=("conteggio",),
        output_dir=str(tmp_path / "out"), **campi,
    )


# Configurazione


def test_config_measure_cost_e_threads():
    (config,) = parse_experiments({**BASE, "measure_cost": True, "threads": 4})
    assert (config.measure_cost, config.threads) == (True, 4)
    assert config.to_dict()["measure_cost"] is True and config.to_dict()["threads"] == 4
    (senza,) = parse_experiments(BASE)
    assert (senza.measure_cost, senza.threads) == (False, None)


def test_config_senza_costo_conserva_dizionario_e_hash():
    """Le configurazioni scritte prima di RNF10 hanno lo stesso hash di prima."""
    (config,) = parse_experiments({**BASE, "measure_cost": False})
    assert "measure_cost" not in config.to_dict() and "threads" not in config.to_dict()
    assert config.hash() == parse_experiments(BASE)[0].hash()
    assert parse_experiments({**BASE, "measure_cost": True})[0].hash() != config.hash()


@pytest.mark.parametrize(
    ("chiave", "valore"),
    [("measure_cost", "sì"), ("measure_cost", 1), ("threads", 0), ("threads", 2.5), ("threads", True)],
)
def test_config_costo_valori_non_validi(chiave, valore):
    with pytest.raises(ConfigError, match=chiave):
        parse_experiments({**BASE, chiave: valore})


# Esecuzione


def test_run_experiment_registra_latenze_e_memoria(tmp_path):
    comando = RunExperiment(_config(tmp_path, measure_cost=True), Pipeline(), componenti(), RADICE)
    assert comando.isolated
    record = comando.execute()
    # run, 3 predizioni, conteggio, 5 riassunti delle latenze, memoria e thread
    assert validate_file(record.results_path) == 1 + 3 + 1 + 5 + 2
    righe = [json.loads(r) for r in open(record.results_path, encoding="utf-8")]
    predizioni = [r for r in righe if r["record"] == "prediction"]
    assert len(predizioni) == 3
    for p in predizioni:
        assert set(p["latency_ms"]) == {*COST_STAGES, "total"}
    metriche = {r["name"]: r for r in righe if r["record"] == "metric"}
    assert metriche["peak_memory_MB"]["value"] > 0 and metriche["peak_memory_MB"]["perturbations"] == []
    assert metriche["torch_threads"]["value"] == torch.get_num_threads()
    assert "conteggio" in metriche
    (run,) = [r for r in righe if r["record"] == "run"]
    assert run["runtime"].startswith("NumPy; ") and run["runtime"].endswith(f"{torch.get_num_threads()} thread di PyTorch")
    mediane = sorted(p["latency_ms"]["total"] for p in predizioni)[1]
    assert metriche["latency_ms_median_total"]["value"] == pytest.approx(mediane)
    assert {f"latency_ms_median_{s}" for s in COST_STAGES} <= set(metriche)
    assert metriche["latency_ms_p95_total"]["value"] >= mediane


def test_riassunto_delle_latenze():
    misure = [{"preprocess": 1.0, "model": m, "postprocess": 0.5, "total": m + 2} for m in (10.0, 20.0, 30.0, 40.0)]
    valori = {r.name: r.value for r in latency_summary(misure)}
    assert valori["latency_ms_median_model"] == 25.0
    assert valori["latency_ms_median_total"] == 27.0
    assert valori["latency_ms_p95_total"] == pytest.approx(40.5)
    with pytest.raises(ValueError, match="nessuna misura"):
        latency_summary([])


def test_run_experiment_senza_costo_non_scrive_latenze(tmp_path):
    comando = RunExperiment(_config(tmp_path), Pipeline(), componenti(), RADICE)
    assert not comando.isolated
    rs = ResultSet.from_jsonl(comando.execute().results_path)
    (run,) = rs.runs()
    assert run.runtime == "NumPy"
    assert {r["metric"] for r in rs.metric_table()} == {"conteggio"}
    assert all(r.get("latency_ms") is None for r in map(json.loads, open(comando.results_path, encoding="utf-8")))


def test_run_experiment_fissa_i_thread(tmp_path):
    prima = torch.get_num_threads()
    try:
        record = RunExperiment(_config(tmp_path, measure_cost=True, threads=2), Pipeline(), componenti(), RADICE).execute()
        assert torch.get_num_threads() == 2
        metriche = {r["metric"]: r["value"] for r in ResultSet.from_jsonl(record.results_path).metric_table()}
        assert metriche["torch_threads"] == 2
    finally:
        torch.set_num_threads(prima)


def test_run_experiment_thread_cambiati_durante_le_misure(tmp_path, monkeypatch):
    from boss_bench.application.pipeline import Pipeline as Base

    class Disturbo(Base):
        def run(self, *args, **kwargs):
            torch.set_num_threads(3)
            return super().run(*args, **kwargs)

    prima = torch.get_num_threads()
    try:
        with pytest.raises(RuntimeError, match="thread di PyTorch sono passati da 2 a 3"):
            RunExperiment(_config(tmp_path, measure_cost=True, threads=2), Disturbo(), componenti(), RADICE).execute()
    finally:
        torch.set_num_threads(prima)
    assert not (tmp_path / "out").exists()


def test_rete_che_non_misura_il_modello_si_ferma(tmp_path):
    with pytest.raises(RuntimeError, match="non misura lo stadio 'model'"):
        RunExperiment(_config(tmp_path, network="finta", measure_cost=True), Pipeline(), componenti(), RADICE).execute()


def test_memoria_di_picco_in_mb():
    assert 1 < peak_memory_mb() < 1e6


def test_nome_del_processore():
    assert processor_name().strip()


# Processo isolato


class ComandoIsolato(Command):
    """Comando che restituisce il PID del processo in cui gira."""

    isolated = True

    def __init__(self, guasto=False):
        self.guasto = guasto

    def execute(self):
        if self.guasto:
            raise ValueError("guasto nel processo isolato")
        return RunRecord(str(os.getpid()), "h", 0, "c", {"numpy": "2"}, "p")


def test_batch_runner_esegue_i_comandi_isolati_in_un_processo_nuovo(tmp_path):
    runner = BatchRunner(RunLog(tmp_path / "run_log.jsonl"))
    runner.submit(ComandoIsolato())
    runner.submit(ComandoIsolato())
    primo, secondo = runner.run_all()
    assert len({primo.run_id, secondo.run_id, str(os.getpid())}) == 3


def test_batch_runner_errore_nel_processo_isolato(tmp_path):
    log = RunLog(tmp_path / "run_log.jsonl")
    runner = BatchRunner(log)
    runner.submit(ComandoIsolato(guasto=True))
    with pytest.raises(ValueError, match="guasto nel processo isolato"):
        runner.run_all()
    assert log.records == []
