"""Test della riproduzione con un solo comando (``boss-bench reproduce``, RNF7)."""

import hashlib
import json
import subprocess

import pytest
import yaml

from boss_bench.application import (
    ComponentNotAvailableError,
    ConfigError,
    DatasetRegistry,
    check_datasets,
    fetch_weights,
    read_plan,
    reproduce,
)
from boss_bench.application.cli import main
from boss_bench.application.reproduce import RUN_LOG_NAME
from boss_bench.domain.detectors import WeightsError
from boss_bench.schema import validate_file

from .finti import CMAP, RADICE, DatasetFinto, componenti, yaml_esperimento

PESI = b"pesi finti"


def _scrivi(percorso, dati):
    percorso.parent.mkdir(parents=True, exist_ok=True)
    percorso.write_text(yaml.safe_dump(dati), encoding="utf-8")
    return percorso


@pytest.fixture
def radice(tmp_path):
    """Un repository git minimo con l'elenco dei pesi, un esperimento e il piano."""
    subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
    subprocess.run(
        ["git", "-C", str(tmp_path), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "--allow-empty", "-m", "0"],
        check=True,
    )
    _scrivi(tmp_path / "configs" / "weights.yaml", {
        "finta": {"file": "finta.pt", "url": "http://esempio/finta.pt", "sha256": hashlib.sha256(PESI).hexdigest()},
    })
    esperimenti = tmp_path / "configs" / "experiments"
    esperimenti.mkdir(parents=True)
    yaml_esperimento(esperimenti, "results/finti")
    _scrivi(tmp_path / "configs" / "riproduzione.yaml", {
        "results_dir": "results",
        "report_dir": "results/report",
        "experiments": ["configs/experiments/esperimento.yaml"],
    })
    return tmp_path


class Scaricatore:
    """Finto download: scrive ``contenuto`` e ricorda gli indirizzi."""

    def __init__(self, contenuto=PESI):
        self.contenuto = contenuto
        self.url = []

    def __call__(self, url, destinazione):
        self.url.append(url)
        destinazione.write_bytes(self.contenuto)


class Generatore:
    """Finto generatore del report."""

    def __init__(self):
        self.chiamate = []

    def generate(self, records, results_dir, report_dir):
        self.chiamate.append((list(records), results_dir, report_dir))
        report_dir.mkdir(parents=True, exist_ok=True)
        uscita = report_dir / "report.md"
        uscita.write_text("report", encoding="utf-8")
        return [uscita]


def _zitto(_):
    pass


# --- Piano ------------------------------------------------------------------------------

def test_read_plan(radice):
    piano = read_plan("configs/riproduzione.yaml", radice)
    assert piano.experiments == (radice / "configs" / "experiments" / "esperimento.yaml",)
    assert piano.results_dir == radice / "results"
    assert piano.report_dir == radice / "results" / "report"


def test_read_plan_file_mancante(radice):
    with pytest.raises(FileNotFoundError, match="piano di riproduzione"):
        read_plan("configs/nessuno.yaml", radice)


@pytest.mark.parametrize(
    ("dati", "messaggio"),
    [
        ([], "dizionario"),
        ({"results_dir": "results", "report_dir": "r"}, "chiavi attese"),
        ({"results_dir": "results", "report_dir": "r", "experiments": [], "altro": 1}, "chiavi attese"),
        ({"results_dir": "results", "report_dir": "r", "experiments": []}, "lista non vuota"),
        ({"results_dir": "results", "report_dir": "r", "experiments": [3]}, "percorso"),
        ({"results_dir": "", "report_dir": "r", "experiments": ["configs/experiments/esperimento.yaml"]}, "percorso"),
        (
            {"results_dir": "results", "report_dir": "r",
             "experiments": ["configs/experiments/esperimento.yaml", "configs/experiments/esperimento.yaml"]},
            "ripetuto",
        ),
    ],
)
def test_read_plan_non_valido(radice, dati, messaggio):
    piano = _scrivi(radice / "piano.yaml", dati)
    with pytest.raises(ConfigError, match=messaggio):
        read_plan(piano, radice)


def test_read_plan_esperimento_mancante(radice):
    piano = _scrivi(radice / "piano.yaml", {"results_dir": "results", "report_dir": "r", "experiments": ["nessuno.yaml"]})
    with pytest.raises(FileNotFoundError, match="esperimenti del piano"):
        read_plan(piano, radice)


def test_read_plan_yaml_rotto(radice):
    piano = radice / "piano.yaml"
    piano.write_text("experiments: [", encoding="utf-8")
    with pytest.raises(ConfigError, match="YAML"):
        read_plan(piano, radice)


# --- Pesi -------------------------------------------------------------------------------

def test_fetch_weights_scarica_solo_i_mancanti(radice):
    scarica = Scaricatore()
    elenco = radice / "configs" / "weights.yaml"
    percorsi = fetch_weights(elenco, radice / "weights", fetch=scarica, report=_zitto)
    assert percorsi == [radice / "weights" / "finta.pt"]
    assert scarica.url == ["http://esempio/finta.pt"]
    fetch_weights(elenco, radice / "weights", fetch=scarica, report=_zitto)
    assert len(scarica.url) == 1


def test_fetch_weights_hash_sbagliato(radice):
    with pytest.raises(WeightsError, match="hash"):
        fetch_weights(radice / "configs" / "weights.yaml", radice / "weights", fetch=Scaricatore(b"altro"), report=_zitto)


@pytest.mark.parametrize("dati", [{}, {"finta": {"file": "f.pt"}}, {"finta": "f.pt"}])
def test_fetch_weights_elenco_non_valido(radice, dati):
    elenco = _scrivi(radice / "pesi.yaml", dati)
    with pytest.raises(ConfigError):
        fetch_weights(elenco, radice / "weights", fetch=Scaricatore(), report=_zitto)


# --- Dati -------------------------------------------------------------------------------

def test_check_datasets():
    righe = []
    check_datasets(componenti(), ["finto"], report=righe.append)
    assert righe == ["finto: dati presenti"]


def test_check_datasets_vuoto():
    comp = componenti()
    comp.datasets = DatasetRegistry({"vuoto": {"adapter": "finto", "n": 0}}, CMAP, RADICE)
    comp.datasets.adapters.register("finto", DatasetFinto)
    with pytest.raises(ValueError, match="non ha immagini"):
        check_datasets(comp, ["vuoto"], report=_zitto)


# --- reproduce --------------------------------------------------------------------------

def test_reproduce_senza_generatore_si_ferma_prima_di_tutto(radice):
    scarica = Scaricatore()
    with pytest.raises(ComponentNotAvailableError, match="--skip-report"):
        reproduce("configs/riproduzione.yaml", radice, components=componenti(), fetch=scarica, report=_zitto)
    assert scarica.url == []
    assert not (radice / "results").exists()


def test_reproduce_completo(radice):
    generatore = Generatore()
    esito = reproduce(
        "configs/riproduzione.yaml", radice, components=componenti(), report_generator=generatore,
        fetch=Scaricatore(), report=_zitto,
    )
    assert [r.run_id for r in esito.records] == ["finta__finto"]
    assert esito.log_path == radice / "results" / RUN_LOG_NAME
    assert esito.records[0].results_path == "results/finti/finta__finto.jsonl"
    validate_file(radice / esito.records[0].results_path)
    registro = [json.loads(r) for r in esito.log_path.read_text(encoding="utf-8").splitlines()]
    assert [r["run_id"] for r in registro] == ["finta__finto"]
    assert esito.report_paths == (radice / "results" / "report" / "report.md",)
    (records, results_dir, report_dir), = generatore.chiamate
    assert records == list(esito.records)
    assert (results_dir, report_dir) == (radice / "results", radice / "results" / "report")


def test_reproduce_skip_report(radice):
    righe = []
    esito = reproduce(
        "configs/riproduzione.yaml", radice, components=componenti(), skip_report=True,
        fetch=Scaricatore(), report=righe.append,
    )
    assert esito.report_paths == ()
    assert righe[-1] == "Report non generato (--skip-report)"
    assert "finto: dati presenti" in righe


def test_reproduce_prova_ridotta_separata(radice):
    esito = reproduce(
        "configs/riproduzione.yaml", radice, components=componenti(), report_generator=Generatore(),
        max_images=2, device="cuda:9", fetch=Scaricatore(), report=_zitto,
    )
    assert esito.log_path == radice / "results" / "prova-2" / RUN_LOG_NAME
    record = esito.records[0]
    assert record.results_path == "results/prova-2/finti/finta__finto.jsonl"
    assert record.config["max_images"] == 2
    assert record.config["device"] == "cuda:9"
    assert esito.report_paths == (radice / "results" / "prova-2" / "report" / "report.md",)
    assert not (radice / "results" / "finti").exists()


def test_reproduce_max_images_non_valido(radice):
    with pytest.raises(ValueError, match="positivo"):
        reproduce("configs/riproduzione.yaml", radice, components=componenti(), skip_report=True,
                  max_images=0, fetch=Scaricatore(), report=_zitto)


def test_reproduce_output_dir_fuori_da_results(radice):
    yaml_esperimento(radice / "configs" / "experiments", "altrove")
    with pytest.raises(ConfigError, match="RNF6"):
        reproduce("configs/riproduzione.yaml", radice, components=componenti(), skip_report=True,
                  fetch=Scaricatore(), report=_zitto)


def test_reproduce_esperimenti_ripetuti(radice):
    esperimenti = radice / "configs" / "experiments"
    (esperimenti / "copia.yaml").write_bytes((esperimenti / "esperimento.yaml").read_bytes())
    _scrivi(radice / "configs" / "riproduzione.yaml", {
        "results_dir": "results", "report_dir": "results/report",
        "experiments": ["configs/experiments/esperimento.yaml", "configs/experiments/copia.yaml"],
    })
    with pytest.raises(ConfigError, match="ripetuti"):
        reproduce("configs/riproduzione.yaml", radice, components=componenti(), skip_report=True,
                  fetch=Scaricatore(), report=_zitto)


def test_reproduce_esperimenti_ripetuti_con_percorsi_scritti_diversi(radice):
    """``results/finti``, ``results/finti/`` e ``./results/finti`` sono la stessa cartella."""
    esperimenti = radice / "configs" / "experiments"
    for nome, uscita in (("a", "results/finti/"), ("b", "./results/finti")):
        (esperimenti / nome).mkdir()
        yaml_esperimento(esperimenti / nome, uscita)
    _scrivi(radice / "configs" / "riproduzione.yaml", {
        "results_dir": "results", "report_dir": "results/report",
        "experiments": ["configs/experiments/a/esperimento.yaml", "configs/experiments/b/esperimento.yaml"],
    })
    with pytest.raises(ConfigError, match="results/finti/finta__finto.jsonl"):
        reproduce("configs/riproduzione.yaml", radice, components=componenti(), skip_report=True,
                  fetch=Scaricatore(), report=_zitto)


def test_cli_collega_il_generatore_del_livello_di_uscita(radice):
    """Il generatore della CLI scrive davvero il report delle esecuzioni riprodotte."""
    from boss_bench.application.cli import report_generator

    risultato = reproduce("configs/riproduzione.yaml", radice, components=componenti(),
                          report_generator=report_generator(radice), fetch=Scaricatore(), report=_zitto)
    nomi = {p.relative_to(radice).as_posix() for p in risultato.report_paths}
    assert {"results/report/finti/report.md", "results/report/finti/report.tex"} <= nomi
    testo = (radice / "results/report/finti/report.md").read_text(encoding="utf-8")
    assert "conteggio" in testo and "finta" in testo


def test_cli_passa_le_opzioni_a_reproduce(tmp_path, monkeypatch, capsys):
    from boss_bench.application import cli
    from boss_bench.application.reproduce import ReproductionResult

    chiamate = []

    def finto(plan, root, **kwargs):
        chiamate.append((plan, root, kwargs))
        return ReproductionResult(records=(), log_path=root / "results" / RUN_LOG_NAME, report_paths=())

    monkeypatch.setattr(cli, "reproduce", finto)
    assert cli.main(["reproduce", "piano.yaml", "--root", str(tmp_path), "--max-images", "5",
                     "--device", "cuda", "--skip-report"]) == 0
    ((piano, radice_passata, opzioni),) = chiamate
    assert str(piano) == "piano.yaml" and radice_passata == tmp_path.resolve()
    assert (opzioni["max_images"], opzioni["device"], opzioni["skip_report"]) == (5, "cuda", True)
    assert cli.main(["reproduce", "--root", str(tmp_path)]) == 0
    assert (chiamate[1][2]["max_images"], chiamate[1][2]["device"], chiamate[1][2]["skip_report"]) == (None, None, False)
    assert "registro delle esecuzioni" in capsys.readouterr().out


def test_download_rinomina_solo_a_file_completo(tmp_path):
    from urllib.error import URLError

    from boss_bench.application.reproduce import download

    sorgente = tmp_path / "sorgente.pt"
    sorgente.write_bytes(b"x" * (3 << 20))  # piu' blocchi da 1 MiB
    destinazione = tmp_path / "pesi" / "rete.pt"
    destinazione.parent.mkdir()
    download(sorgente.as_uri(), destinazione)
    assert destinazione.read_bytes() == sorgente.read_bytes()
    assert not (destinazione.parent / "rete.pt.parziale").exists()
    with pytest.raises(URLError):
        download((tmp_path / "manca.pt").as_uri(), tmp_path / "pesi" / "altra.pt")
    assert sorted(p.name for p in destinazione.parent.iterdir()) == ["rete.pt"]


def test_download_interrotto_non_lascia_il_file_finale(tmp_path, monkeypatch):
    """Una connessione che cade a meta' non deve lasciare un file troncato con il nome finale."""
    import urllib.request

    from boss_bench.application.reproduce import download

    class RispostaInterrotta:
        def __init__(self):
            self.letture = 0

        def __enter__(self):
            return self

        def __exit__(self, *errore):
            return False

        def read(self, dimensione):
            self.letture += 1
            if self.letture > 1:
                raise OSError("connessione interrotta")
            return b"x" * dimensione

    monkeypatch.setattr(urllib.request, "urlopen", lambda url, timeout: RispostaInterrotta())
    destinazione = tmp_path / "rete.pt"
    with pytest.raises(OSError, match="interrotta"):
        download("http://esempio.invalid/rete.pt", destinazione)
    assert not destinazione.exists()


def test_piano_del_repository_valido():
    piano = read_plan("configs/riproduzione.yaml", RADICE)
    assert piano.results_dir == RADICE / "results"
    from boss_bench.application import read_experiments
    for file in piano.experiments:
        for config in read_experiments(file):
            assert (RADICE / config.output_dir).resolve().is_relative_to(piano.results_dir)


def test_reproduce_metrica_sconosciuta_si_ferma_prima_degli_esperimenti(radice):
    """Un nome sbagliato nel YAML ferma tutto prima di caricare reti e immagini (RNF8)."""
    yaml_esperimento(radice / "configs" / "experiments", "results/finti", metrics=["inesistente"])
    with pytest.raises(KeyError, match="inesistente"):
        reproduce("configs/riproduzione.yaml", radice, components=componenti(), skip_report=True,
                  fetch=Scaricatore(), report=_zitto)
    assert not (radice / "results").exists()


def test_reproduce_perturbazioni_scollegate_si_ferma_prima_degli_esperimenti(radice):
    with pytest.raises(ComponentNotAvailableError, match="perturbazioni"):
        reproduce("configs/riproduzione.yaml", radice, components=componenti(perturbazioni=False),
                  skip_report=True, fetch=Scaricatore(), report=_zitto)
    assert not (radice / "results").exists()


def test_check_components_crea_ogni_combinazione_una_volta(radice):
    from boss_bench.application import check_components
    from boss_bench.application.loader import ConfigLoader

    comp = componenti()
    loader = ConfigLoader(comp, radice)
    configs = [c.config for c in loader.load(radice / "configs" / "experiments" / "esperimento.yaml")]
    righe = []
    check_components(comp, configs, report=righe.append)
    assert [specs for specs, _ in comp.perturbations.chiamate] == [
        [{"name": "rumore", "severity": 1}], [{"name": "rumore", "severity": 3}]
    ]
    assert righe == ["1 insiemi di metriche e 2 condizioni perturbate verificati"]
