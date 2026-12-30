"""Test di ``scripts/prepara_consegna.py`` su un repository git temporaneo."""

import importlib.util
import subprocess
import zipfile
from pathlib import Path

import pytest

RADICE = Path(__file__).resolve().parents[2]


def _script():
    spec = importlib.util.spec_from_file_location("prepara_consegna", RADICE / "scripts" / "prepara_consegna.py")
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def _git(cartella: Path, *argomenti: str) -> None:
    subprocess.run(["git", "-C", str(cartella), *argomenti], check=True, capture_output=True)


def _repo(tmp_path: Path) -> Path:
    """Crea un repository con un file tracciato, uno ignorato e un commit."""
    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-q")
    _git(repo, "config", "user.email", "test@example.com")
    _git(repo, "config", "user.name", "Test")
    _git(repo, "config", "core.autocrlf", "false")  # git per Windows lo attiva e cambia i fine riga nello zip
    (repo / "codice.py").write_text("print('ciao')\n", encoding="utf-8", newline="\n")
    (repo / ".gitignore").write_text("data/\n", encoding="utf-8")
    (repo / "data").mkdir()
    (repo / "data" / "immagine.jpg").write_bytes(b"dati")
    _git(repo, "add", "codice.py", ".gitignore")
    _git(repo, "commit", "-q", "-m", "primo")
    return repo


def _documenti(tmp_path: Path) -> dict[str, Path]:
    cartella = tmp_path / "documenti"
    cartella.mkdir()
    documenti = {"relazione": cartella / "main.pdf", "presentazione": cartella / "slide.pptx",
                 "video": cartella / "demo.MP4"}
    for percorso in documenti.values():
        percorso.write_bytes(b"contenuto")
    return documenti


def test_lo_zip_contiene_documenti_codice_e_link(tmp_path):
    modulo = _script()
    repo = _repo(tmp_path)
    zip_scritto = modulo.prepara(repo, portavoce="Mitola", uscita=tmp_path, **_documenti(tmp_path))

    assert zip_scritto.name == "11_Final-Submission_Mitola_BOSS.zip"
    cartella = "11_Final-Submission_Mitola_BOSS"
    with zipfile.ZipFile(zip_scritto) as archivio:
        assert sorted(archivio.namelist()) == sorted(
            f"{cartella}/{nome}"
            for nome in ("Relazione.pdf", "Presentazione.pptx", "Video_demo.mp4", "Codice.zip", "Repository.txt")
        )
        link = archivio.read(f"{cartella}/Repository.txt").decode("utf-8")
        archivio.extract(f"{cartella}/Codice.zip", tmp_path)
    commit = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    assert modulo.REPOSITORY in link and commit in link
    with zipfile.ZipFile(tmp_path / cartella / "Codice.zip") as codice:
        # Solo i file tracciati: i dati ignorati da git restano fuori.
        assert sorted(codice.namelist()) == ["sapd-boss/", "sapd-boss/.gitignore", "sapd-boss/codice.py"]


def test_modifiche_non_salvate_fermano_lo_script(tmp_path):
    modulo = _script()
    repo = _repo(tmp_path)
    documenti = _documenti(tmp_path)
    (repo / "codice.py").write_text("print('modificato')\n", encoding="utf-8")
    with pytest.raises(RuntimeError, match="modifiche non salvate"):
        modulo.prepara(repo, portavoce="Mitola", uscita=tmp_path, **documenti)
    assert not list(tmp_path.glob("*.zip"))

    zip_scritto = modulo.prepara(repo, portavoce="Mitola", uscita=tmp_path, consenti_modifiche=True, **documenti)
    assert zip_scritto.is_file()


def test_commit_diverso_da_head_non_guarda_la_cartella_di_lavoro(tmp_path):
    """Il commit indicato si estrae da git: le modifiche non salvate non lo toccano e non lo bloccano."""
    modulo = _script()
    repo = _repo(tmp_path)
    documenti = _documenti(tmp_path)
    primo = subprocess.run(["git", "-C", str(repo), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    (repo / "codice.py").write_text("print('secondo')\n", encoding="utf-8")
    _git(repo, "commit", "-q", "-am", "secondo")
    (repo / "codice.py").write_text("print('non salvato')\n", encoding="utf-8")
    with pytest.raises(RuntimeError, match="modifiche non salvate"):
        modulo.prepara(repo, portavoce="Mitola", uscita=tmp_path, riferimento="HEAD", **documenti)
    zip_scritto = modulo.prepara(repo, portavoce="Mitola", uscita=tmp_path, riferimento=primo, **documenti)
    cartella = "11_Final-Submission_Mitola_BOSS"
    with zipfile.ZipFile(zip_scritto) as archivio:
        archivio.extract(f"{cartella}/Codice.zip", tmp_path)
    with zipfile.ZipFile(tmp_path / cartella / "Codice.zip") as codice:
        assert codice.read("sapd-boss/codice.py") == b"print('ciao')\n"


def test_scrittura_interrotta_non_lascia_lo_zip(tmp_path, monkeypatch):
    """Un errore a metà scrittura non lascia né lo zip della consegna né quello provvisorio."""
    modulo = _script()
    repo = _repo(tmp_path)
    documenti = _documenti(tmp_path)

    def interrotta(self, *argomenti, **opzioni):
        raise OSError("disco pieno")

    monkeypatch.setattr(zipfile.ZipFile, "writestr", interrotta)
    with pytest.raises(OSError, match="disco pieno"):
        modulo.prepara(repo, portavoce="Mitola", uscita=tmp_path, **documenti)
    assert not list(tmp_path.glob("11_Final-Submission_*"))
    monkeypatch.undo()
    assert modulo.prepara(repo, portavoce="Mitola", uscita=tmp_path, **documenti).is_file()


@pytest.mark.parametrize(
    ("modifica", "errore", "messaggio"),
    [
        (lambda d: d["video"].unlink(), FileNotFoundError, "video demo: file non trovato"),
        (lambda d: d["relazione"].write_bytes(b""), FileNotFoundError, "relazione: il file è vuoto"),
        (lambda d: d.update(presentazione=d["presentazione"].rename(d["presentazione"].with_suffix(".pdf"))),
         ValueError, "presentazione: estensione"),
    ],
)
def test_documenti_mancanti_o_sbagliati(tmp_path, modifica, errore, messaggio):
    modulo = _script()
    repo = _repo(tmp_path)
    documenti = _documenti(tmp_path)
    modifica(documenti)
    with pytest.raises(errore, match=messaggio):
        modulo.prepara(repo, portavoce="Mitola", uscita=tmp_path, **documenti)


def test_zip_esistente_e_commit_inesistente(tmp_path):
    modulo = _script()
    repo = _repo(tmp_path)
    documenti = _documenti(tmp_path)
    (tmp_path / "11_Final-Submission_Mitola_BOSS.zip").write_bytes(b"vecchio")
    with pytest.raises(FileExistsError, match="esiste già"):
        modulo.prepara(repo, portavoce="Mitola", uscita=tmp_path, **documenti)
    with pytest.raises(RuntimeError, match="rev-parse"):
        modulo.prepara(repo, portavoce="Rossi", uscita=tmp_path, riferimento="nessuno", **documenti)


@pytest.mark.parametrize("portavoce", ["", "De Rossi"])
def test_portavoce_non_valido(portavoce):
    with pytest.raises(ValueError, match="portavoce non valido"):
        _script().nome_zip(11, portavoce, "BOSS")
