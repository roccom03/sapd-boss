"""Test di Pipeline, RunExperiment, BatchRunner, RunLog, ConfigLoader e CLI."""

import json
import subprocess

import numpy as np
import pytest

from boss_bench.application import (
    BatchRunner,
    Command,
    ComponentNotAvailableError,
    ConfigError,
    ConfigLoader,
    Pipeline,
    RunExperiment,
    RunLog,
    RunRecord,
    UnknownComponentError,
    git_commit,
    image_rng,
    library_versions,
    seed_everything,
)
from boss_bench.application.cli import RUN_LOG_NAME, main, run_experiments
from boss_bench.application.config import ExperimentConfig
from boss_bench.schema import ResultSet, RunMetadata, SchemaValidationError, validate_file

from .finti import CMAP, RADICE, DatasetFinto, EvaluatorFinto, ReteFinta, Rumore, componenti, yaml_esperimento


def _meta(run_id="r"):
    return RunMetadata(
        run_id=run_id, network="finta", network_version="v0", dataset="finto", dataset_version="v1",
        dataset_license="nessuna", input_resolution="nativa", runtime="NumPy", image_decoding="PIL",
        warmup_iterations=0, seed=7, commit="abc", library_versions={"numpy": "2"},
    )


# --- Pipeline ----------------------------------------------------------------------------


def test_pipeline_pulito_con_metriche():
    rs = Pipeline().run(DatasetFinto(class_map=CMAP), None, ReteFinta(class_map=CMAP), EvaluatorFinto([_Conta()]), run=_meta(), seed=7)
    assert len(rs.predictions()) == 3
    assert rs.metric_table()[0]["value"] == 3.0


class _Conta:
    def compute(self, predictions, ground_truth):
        from boss_bench.schema import MetricResult

        return MetricResult("conteggio", "finta", float(len(predictions)))


def test_pipeline_perturbata_riproducibile_e_dipendente_dal_seme():
    dataset, rete = DatasetFinto(class_map=CMAP), ReteFinta(class_map=CMAP, score_threshold=0.0)
    rumore = Rumore([{"name": "rumore", "severity": 3}])

    def punteggi(seme):
        rs = Pipeline().run(dataset, rumore, rete, None, run=_meta(), condition=[("rumore", 3)], seed=seme)
        return [p["detections"][0].score for p in rs.predictions()]

    assert punteggi(7) == punteggi(7)
    assert punteggi(7) != punteggi(8)


def test_pipeline_aggiunge_a_un_insieme_esistente():
    dataset, rete = DatasetFinto(class_map=CMAP), ReteFinta(class_map=CMAP)
    rs = Pipeline().run(dataset, None, rete, None, run=_meta(), seed=0)
    rs = Pipeline().run(dataset, Rumore([{"name": "rumore", "severity": 1}]), rete, None, run=_meta(),
                        condition=[("rumore", 1)], seed=0, results=rs)
    assert len(rs.predictions()) == 6 and len(rs.runs()) == 1


def test_pipeline_errori():
    dataset, rete = DatasetFinto(class_map=CMAP), ReteFinta(class_map=CMAP)
    with pytest.raises(ValueError, match="incoerente"):
        Pipeline().run(dataset, None, rete, None, run=_meta(), condition=[("rumore", 1)], seed=0)
    with pytest.raises(ValueError, match="incoerente"):
        Pipeline().run(dataset, Rumore([]), rete, None, run=_meta(), seed=0)
    with pytest.raises(ValueError, match="non ha restituito"):
        Pipeline().run(DatasetFinto(class_map=CMAP, n=0), None, rete, None, run=_meta(), seed=0)

    class Ritaglio:
        def apply(self, image, rng):
            return image[:4]

    with pytest.raises(SchemaValidationError, match="forma"):
        Pipeline().run(dataset, Ritaglio(), rete, None, run=_meta(), condition=[("ritaglio", 1)], seed=0)

    class Virgola:
        def apply(self, image, rng):
            return image.astype(np.float32)

    with pytest.raises(SchemaValidationError):
        Pipeline().run(dataset, Virgola(), rete, None, run=_meta(), condition=[("virgola", 1)], seed=0)


def test_pipeline_non_modifica_l_immagine_originale():
    immagini = []

    class Distruttiva:
        def apply(self, image, rng):
            immagini.append(image)
            image[:] = 0
            return image

    class Fisso(DatasetFinto):
        def __init__(self, **kw):
            super().__init__(**kw)
            self.immagine = np.full((16, 24, 3), 99, dtype=np.uint8)

        def samples(self):
            from boss_bench.schema import Sample

            yield Sample(image_id="x", image=self.immagine)

    dataset = Fisso(class_map=CMAP)
    Pipeline().run(dataset, Distruttiva(), ReteFinta(class_map=CMAP), None, run=_meta(), condition=[("d", 1)], seed=0)
    assert int(dataset.immagine[0, 0, 0]) == 99


def test_image_rng_indipendente_dall_ordine():
    a = image_rng(1, (("fog", 1),), "img").integers(0, 10**9)
    assert a == image_rng(1, (("fog", 1),), "img").integers(0, 10**9)
    assert a != image_rng(1, (("fog", 2),), "img").integers(0, 10**9)
    assert a != image_rng(1, (("fog", 1),), "img2").integers(0, 10**9)


# --- RunExperiment, BatchRunner, RunLog --------------------------------------------------


def _config(tmp_path, **kw):
    valori = dict(network="finta", dataset="finto", perturbations=((("rumore", 1),), (("rumore", 3),)), seed=7,
                  metrics=("conteggio",), output_dir=str(tmp_path / "out"))
    valori.update(kw)
    return ExperimentConfig(**valori)


def test_run_experiment_scrive_risultati_validi(tmp_path):
    componenti_finti = componenti()
    comando = RunExperiment(_config(tmp_path), Pipeline(), componenti_finti, RADICE)
    record = comando.execute()
    assert record.run_id == "finta__finto"
    assert record.results_path == (tmp_path / "out" / "finta__finto.jsonl").as_posix()
    assert validate_file(record.results_path) == 1 + 3 * 3 + 3
    rs = ResultSet.from_jsonl(record.results_path)
    (run,) = rs.runs()
    assert (run.seed, run.commit, run.dataset_version) == (7, record.commit, "v1")
    assert run.library_versions == record.library_versions
    assert [r["perturbations"] for r in rs.metric_table()] == [[], [{"name": "rumore", "severity": 1}], [{"name": "rumore", "severity": 3}]]
    assert record.config_hash == comando.config.hash() and record.config["seed"] == 7
    assert componenti_finti.perturbations.chiamate == [([{"name": "rumore", "severity": 1}], 7), ([{"name": "rumore", "severity": 3}], 7)]


def test_run_experiment_senza_registri_collegati(tmp_path):
    with pytest.raises(ComponentNotAvailableError, match="perturbazioni"):
        RunExperiment(_config(tmp_path, metrics=()), Pipeline(), componenti(perturbazioni=False), RADICE).execute()
    with pytest.raises(ComponentNotAvailableError, match="metriche"):
        RunExperiment(_config(tmp_path), Pipeline(), componenti(metriche=False), RADICE).execute()
    record = RunExperiment(_config(tmp_path, perturbations=(), metrics=()), Pipeline(),
                           componenti(perturbazioni=False, metriche=False), RADICE).execute()
    assert validate_file(record.results_path) == 1 + 3


def test_run_experiment_metrica_sconosciuta(tmp_path):
    with pytest.raises(KeyError):
        RunExperiment(_config(tmp_path, metrics=("boh",)), Pipeline(), componenti(), RADICE).execute()
    assert not (tmp_path / "out").exists()


def test_run_log_e_batch_runner(tmp_path):
    log = RunLog(tmp_path / "log" / "run_log.jsonl")
    runner = BatchRunner(log)
    with pytest.raises(TypeError):
        runner.submit("non un comando")
    with pytest.raises(TypeError):
        log.append({"run_id": "x"})

    class Fisso(Command):
        def __init__(self, nome):
            self.nome = nome

        def execute(self):
            if self.nome == "guasto":
                raise RuntimeError("guasto esplicito")
            return RunRecord(self.nome, "h", 0, "c", {"numpy": "2"}, "p")

    for nome in ("a", "b", "guasto", "c"):
        runner.submit(Fisso(nome))
    with pytest.raises(RuntimeError, match="guasto esplicito"):
        runner.run_all()
    righe = [json.loads(r) for r in (tmp_path / "log" / "run_log.jsonl").read_text().splitlines()]
    assert [r["run_id"] for r in righe] == ["a", "b"]
    assert [r.run_id for r in log.records] == ["a", "b"]
    assert b"\r" not in (tmp_path / "log" / "run_log.jsonl").read_bytes()  # LF anche su Windows (RNF7)
    assert [c.nome for c in runner.queue] == ["c"]


# --- ConfigLoader e CLI ------------------------------------------------------------------


def test_config_loader(tmp_path):
    comandi = ConfigLoader(componenti(), RADICE).load(yaml_esperimento(tmp_path, tmp_path / "out"))
    assert [c.config.run_id for c in comandi] == ["finta__finto"]
    assert comandi[0].results_path == tmp_path / "out" / "finta__finto.jsonl"
    for chiave, valore in (("networks", ["yolo"]), ("datasets", ["altro"])):
        with pytest.raises(ConfigError, match=chiave):
            ConfigLoader(componenti(), RADICE).load(yaml_esperimento(tmp_path, tmp_path, **{chiave: valore}))


def test_run_experiments_e_registro_predefinito(tmp_path):
    records = run_experiments(yaml_esperimento(tmp_path, tmp_path / "out"), RADICE, components=componenti())
    assert len(records) == 1
    assert (tmp_path / "out" / RUN_LOG_NAME).is_file()


def test_cli_errori_espliciti(tmp_path, capsys):
    with pytest.raises(SystemExit):
        main([])
    with pytest.raises(FileNotFoundError):
        main(["run", str(tmp_path / "manca.yaml"), "--root", str(RADICE)])
    with pytest.raises(ConfigError, match="non definita"):
        main(["run", str(yaml_esperimento(tmp_path, tmp_path)), "--root", str(RADICE)])


# --- Ambiente ----------------------------------------------------------------------------


def test_commit_sporco_solo_per_modifiche_fuori_da_results(tmp_path):
    """Il registro aggiornato in ``results/`` non marca il commit come "-dirty"; il codice sì (RNF6)."""
    git = lambda *args: subprocess.run(["git", *args], cwd=tmp_path, check=True, capture_output=True)
    git("init", "-q")
    (tmp_path / "results").mkdir()
    (tmp_path / "results/run_log.jsonl").write_text("{}\n", encoding="utf-8")
    (tmp_path / "codice.py").write_text("x = 1\n", encoding="utf-8")
    git("add", ".")
    git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "inizio")
    pulito = git_commit(tmp_path)
    assert len(pulito) == 40
    with (tmp_path / "results/run_log.jsonl").open("a", encoding="utf-8") as file:
        file.write("{}\n")
    assert git_commit(tmp_path) == pulito
    assert git_commit(tmp_path / "results") == pulito
    (tmp_path / "codice.py").write_text("x = 2\n", encoding="utf-8")
    assert git_commit(tmp_path / "results") == pulito + "-dirty"


def test_ambiente(tmp_path):
    commit = git_commit(RADICE)
    assert len(commit.removesuffix("-dirty")) == 40
    with pytest.raises(RuntimeError, match="git"):
        git_commit(tmp_path)
    versioni = library_versions()
    assert list(versioni)[0] == "python" and "torch" in versioni
    with pytest.raises(RuntimeError, match="non installato"):
        library_versions(("pacchetto-che-non-esiste",))
    seed_everything(3)
    a = np.random.rand()
    seed_everything(3)
    assert np.random.rand() == a
    with pytest.raises(ValueError):
        seed_everything(-1)


class _SoloCani(DatasetFinto):
    """Dataset che annota i cani e non i gatti (come HomeObjects-3K con le persone)."""

    def __init__(self):
        from boss_bench.data import ClassMap
        from boss_bench.data.adapters import DatasetAdapter

        cmap = ClassMap({"solo_cani": {"cane": "dog", "gatto": None}})
        DatasetAdapter.__init__(self, name="solo_cani", version="v1", license="nessuna", class_map=cmap)
        self.n = 2

    def samples(self):
        from boss_bench.schema import GROUND_TRUTH_SCORE, Detection, Sample

        for i in range(self.n):
            gt = [Detection(box=(1, 1, 5, 5), label="dog", score=GROUND_TRUTH_SCORE)]
            yield Sample(image_id=f"img{i}", image=np.full((16, 24, 3), 200, dtype=np.uint8), ground_truth=gt)


class _ContaRilevamenti:
    def compute(self, predictions, ground_truth):
        from boss_bench.schema import MetricResult

        return MetricResult("rilevamenti", "finta", float(sum(len(p) for p in predictions)))


def test_pipeline_valuta_solo_le_classi_annotate():
    """I gatti trovati in un dataset che non li annota restano nel file ma non nelle metriche."""
    dataset = _SoloCani()
    assert dataset.annotated_classes == frozenset({"dog"})
    rs = Pipeline().run(dataset, None, ReteFinta(class_map=CMAP), EvaluatorFinto([_ContaRilevamenti()]),
                        run=_meta(), seed=7)
    assert [d.label for p in rs.predictions() for d in p["detections"]] == ["cat", "cat"]
    assert rs.metric_table()[0]["value"] == 0.0
