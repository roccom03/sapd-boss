"""Test di ``scripts/estrai_metriche.py`` sul file d'esempio dello schema."""

import gzip
import hashlib
import importlib.util
import json
import shutil
from pathlib import Path

import pytest

from boss_bench.schema import SchemaValidationError, validate_file

RADICE = Path(__file__).resolve().parents[2]
ESEMPIO = RADICE / "tests" / "unit" / "schema" / "dati" / "esempio_valido.jsonl"


def _script():
    spec = importlib.util.spec_from_file_location("estrai_metriche", RADICE / "scripts" / "estrai_metriche.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def _repo(tmp_path: Path, *nomi: str) -> Path:
    """Crea una radice con i file d'esempio in ``results/serie`` e il registro."""
    cartella = tmp_path / "results" / "serie"
    cartella.mkdir(parents=True)
    with (tmp_path / "results" / "run_log.jsonl").open("w", encoding="utf-8") as registro:
        for nome in nomi:
            shutil.copy(ESEMPIO, cartella / nome)
            registro.write(json.dumps({"results_path": f"results/serie/{nome}"}) + "\n")
    return tmp_path


def test_tiene_solo_run_e_metriche_e_scrive_l_archivio(tmp_path):
    radice = _repo(tmp_path, "a.jsonl")
    archivio = _script().main(["--root", str(radice), "--archivio", str(tmp_path / "fuori")])

    metriche = radice / "results" / "serie" / "a.metriche.jsonl"
    validate_file(metriche)
    tipi = [json.loads(r)["record"] for r in metriche.read_text(encoding="utf-8").splitlines()]
    originali = [json.loads(r) for r in ESEMPIO.read_text(encoding="utf-8").splitlines()]
    assert tipi == [r["record"] for r in originali if r["record"] != "prediction"]

    voce = archivio["file"]["results/serie/a.jsonl"]
    assert voce["sha256"] == hashlib.sha256(ESEMPIO.read_bytes()).hexdigest()
    assert voce["record"]["prediction"] == 3
    assert gzip.decompress((tmp_path / "fuori" / voce["archivio"]).read_bytes()) == ESEMPIO.read_bytes()
    assert json.loads((radice / "results" / "archivio.json").read_text(encoding="utf-8")) == archivio


def test_file_ripetuto_nel_registro_compare_una_volta(tmp_path):
    radice = _repo(tmp_path, "a.jsonl", "b.jsonl")
    with (radice / "results" / "run_log.jsonl").open("a", encoding="utf-8") as registro:
        registro.write(json.dumps({"results_path": "results/serie/a.jsonl"}) + "\n")
    assert list(_script().main(["--root", str(radice)])["file"]) == [
        "results/serie/a.jsonl",
        "results/serie/b.jsonl",
    ]


def test_file_mancante_ferma_lo_script(tmp_path):
    radice = _repo(tmp_path, "a.jsonl")
    (radice / "results" / "serie" / "a.jsonl").unlink()
    with pytest.raises(FileNotFoundError):
        _script().main(["--root", str(radice)])


def test_file_non_valido_ferma_lo_script(tmp_path):
    radice = _repo(tmp_path, "a.jsonl")
    (radice / "results" / "serie" / "a.jsonl").write_text("{}\n", encoding="utf-8")
    with pytest.raises(SchemaValidationError):
        _script().main(["--root", str(radice)])
    assert not (radice / "results" / "archivio.json").exists()


def test_copia_gia_archiviata_non_si_riscrive(tmp_path):
    radice = _repo(tmp_path, "a.jsonl")
    fuori = tmp_path / "fuori"
    script = _script()
    script.main(["--root", str(radice), "--archivio", str(fuori)])
    copia = fuori / "results" / "serie" / "a.jsonl.gz"
    prima = copia.stat().st_mtime_ns
    script.main(["--root", str(radice), "--archivio", str(fuori)])
    assert copia.stat().st_mtime_ns == prima

    copia.write_bytes(gzip.compress(b"diverso"))
    script.main(["--root", str(radice), "--archivio", str(fuori)])
    assert gzip.decompress(copia.read_bytes()) == ESEMPIO.read_bytes()
