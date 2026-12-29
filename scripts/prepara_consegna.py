"""Prepara lo zip della consegna finale del corso SAPD.

La consegna (``docs/assignment/ASSIGNMENT_FINAL.md``) chiede un solo zip con relazione in PDF,
presentazione PowerPoint, video demo, codice sorgente e link al repository. Lo script li
raccoglie in ``<gruppo>_Final-Submission_<Portavoce>_<Piattaforma>.zip``:

- ``Relazione.pdf``, ``Presentazione.pptx`` e ``Video_demo.<estensione>``, copiati dai file dati;
- ``Codice.zip``, il codice del commit indicato estratto con ``git archive``: solo i file
  tracciati, quindi senza dataset, pesi e cartelle locali;
- ``Repository.txt``, con l'indirizzo del repository, il commit e come scaricare dati e pesi.

Un file mancante, un commit inesistente o, se si consegna ``HEAD``, un albero di lavoro con
modifiche non salvate fermano lo script con un errore esplicito. Lo zip si scrive prima con
un nome provvisorio e prende il nome finale solo quando è completo: un'interruzione non
lascia uno zip a metà con il nome della consegna.

Uso::

    python scripts/prepara_consegna.py --relazione docs/latex/_build/main.pdf \\
        --presentazione ../slide/BOSS_bench_presentazione.pptx --video ../video/demo.mp4 \\
        --portavoce Mitola --uscita ..
"""

import argparse
import subprocess
import tempfile
import zipfile
from pathlib import Path

GRUPPO = 11
"""Numero del gruppo nel file *SAPD Project Groups.pdf*."""

PIATTAFORMA = "BOSS"
"""Nome della piattaforma, come nei PDF consegnati prima."""

REPOSITORY = "https://github.com/roccom03/sapd-boss"
"""Indirizzo del repository del progetto."""

ESTENSIONI_VIDEO = {".mp4", ".mkv", ".webm", ".mov"}
"""Formati accettati per il video demo."""


def nome_zip(gruppo: int, portavoce: str, piattaforma: str) -> str:
    """Compone il nome dello zip richiesto dalla consegna.

    Args:
        gruppo: Numero del gruppo.
        portavoce: Cognome del portavoce, senza spazi.
        piattaforma: Nome della piattaforma, senza spazi.

    Returns:
        Il nome del file, per esempio ``11_Final-Submission_Mitola_BOSS.zip``.

    Raises:
        ValueError: Se il cognome o la piattaforma sono vuoti o contengono spazi.
    """
    for campo, valore in (("portavoce", portavoce), ("piattaforma", piattaforma)):
        if not valore or any(c.isspace() for c in valore):
            raise ValueError(f"{campo} non valido: {valore!r} (serve una parola sola, senza spazi)")
    return f"{gruppo}_Final-Submission_{portavoce}_{piattaforma}.zip"


def controlla_file(percorso: Path, estensioni: set[str], descrizione: str) -> Path:
    """Controlla che un file da consegnare esista e abbia l'estensione attesa.

    Args:
        percorso: Il file indicato sulla riga di comando.
        estensioni: Estensioni ammesse, in minuscolo e con il punto.
        descrizione: Nome del documento, usato nei messaggi d'errore.

    Returns:
        Il percorso assoluto del file.

    Raises:
        FileNotFoundError: Se il file non esiste o è vuoto.
        ValueError: Se l'estensione non è tra quelle ammesse.
    """
    percorso = percorso.resolve()
    if not percorso.is_file():
        raise FileNotFoundError(f"{descrizione}: file non trovato: {percorso}")
    if percorso.stat().st_size == 0:
        raise FileNotFoundError(f"{descrizione}: il file è vuoto: {percorso}")
    if percorso.suffix.lower() not in estensioni:
        attese = ", ".join(sorted(estensioni))
        raise ValueError(f"{descrizione}: estensione {percorso.suffix!r} non ammessa (attese: {attese})")
    return percorso


def git(radice: Path, *argomenti: str) -> str:
    """Esegue un comando git nel repository e ne restituisce l'uscita.

    Args:
        radice: Cartella del repository.
        *argomenti: Argomenti del comando, dopo ``git``.

    Returns:
        L'uscita standard, senza spazi finali.

    Raises:
        RuntimeError: Se git termina con un errore; il messaggio riporta quello di git.
    """
    esito = subprocess.run(["git", "-C", str(radice), *argomenti], capture_output=True, text=True)
    if esito.returncode != 0:
        raise RuntimeError(f"git {' '.join(argomenti)} non riuscito: {esito.stderr.strip()}")
    return esito.stdout.strip()


def risolvi_commit(radice: Path, riferimento: str, consenti_modifiche: bool) -> str:
    """Trova il commit da consegnare e controlla che corrisponda a ciò che si vede.

    Args:
        radice: Cartella del repository.
        riferimento: Ramo, etichetta o hash del commit.
        consenti_modifiche: Se falso e il commit è ``HEAD``, modifiche non salvate ai file
            tracciati fermano lo script: il codice consegnato non sarebbe quello della
            cartella. Un commit diverso da ``HEAD`` si estrae da git e non dipende dalla
            cartella di lavoro, quindi le sue modifiche non contano.

    Returns:
        L'hash completo del commit.

    Raises:
        RuntimeError: Se il riferimento non esiste o ci sono modifiche non salvate.
    """
    commit = git(radice, "rev-parse", "--verify", f"{riferimento}^{{commit}}")
    if not consenti_modifiche and commit == git(radice, "rev-parse", "HEAD"):
        modifiche = git(radice, "status", "--porcelain", "--untracked-files=no")
        if modifiche:
            raise RuntimeError(
                "ci sono modifiche non salvate ai file tracciati; fai il commit o usa "
                f"--consenti-modifiche:\n{modifiche}"
            )
    return commit


def testo_repository(commit: str, data: str) -> str:
    """Scrive il contenuto di ``Repository.txt``.

    Args:
        commit: Hash del commit consegnato.
        data: Data del commit, in formato ISO.

    Returns:
        Il testo del file, con a capo finale.
    """
    return (
        "BOSS bench - gruppo 11, Software Architecture and Pattern Design\n"
        "\n"
        f"Repository: {REPOSITORY}\n"
        f"Commit consegnato: {commit} ({data})\n"
        "\n"
        "Codice.zip contiene i file di quel commit. Dataset e pesi delle reti non sono nel\n"
        "repository per dimensione e licenza: il README spiega dove scaricarli e ne riporta\n"
        "gli hash SHA-256. I file completi dei risultati sono nelle release del repository.\n"
        "Per rigenerare i numeri della relazione: boss-bench reproduce (vedi README).\n"
        "Codice.zip non è un clone Git: test ed esperimenti registrano il commit del codice,\n"
        "quindi prima di eseguirli clonare il repository oppure, nella cartella estratta,\n"
        "eseguire git init && git add -A e poi\n"
        "git -c user.name=boss -c user.email=boss@example.invalid commit -m codice\n"
        "(README, sezione Test).\n"
    )


def prepara(
    radice: Path,
    relazione: Path,
    presentazione: Path,
    video: Path,
    portavoce: str,
    uscita: Path,
    riferimento: str = "HEAD",
    consenti_modifiche: bool = False,
) -> Path:
    """Costruisce lo zip della consegna.

    Args:
        radice: Cartella del repository.
        relazione: PDF della relazione.
        presentazione: File PowerPoint della presentazione.
        video: Video demo.
        portavoce: Cognome del portavoce.
        uscita: Cartella dove scrivere lo zip; deve esistere.
        riferimento: Commit da consegnare.
        consenti_modifiche: Vedi :func:`risolvi_commit`.

    Returns:
        Il percorso dello zip scritto.

    Raises:
        FileNotFoundError: Se un documento o la cartella di uscita mancano.
        FileExistsError: Se lo zip esiste già: va cancellato a mano, così non si sovrascrive
            per sbaglio una consegna già controllata.
        RuntimeError: Per gli errori di git.
        ValueError: Per un'estensione o un nome non validi.
    """
    nome = nome_zip(GRUPPO, portavoce, PIATTAFORMA)
    documenti = {
        "Relazione.pdf": controlla_file(relazione, {".pdf"}, "relazione"),
        "Presentazione.pptx": controlla_file(presentazione, {".pptx"}, "presentazione"),
    }
    video = controlla_file(video, ESTENSIONI_VIDEO, "video demo")
    documenti[f"Video_demo{video.suffix.lower()}"] = video
    if not uscita.is_dir():
        raise FileNotFoundError(f"cartella di uscita inesistente: {uscita}")
    destinazione = uscita.resolve() / nome
    if destinazione.exists():
        raise FileExistsError(f"esiste già {destinazione}: cancellalo prima di rigenerarlo")

    commit = risolvi_commit(radice, riferimento, consenti_modifiche)
    data = git(radice, "show", "-s", "--format=%cI", commit)
    cartella = nome.removesuffix(".zip")
    provvisorio = destinazione.with_name(destinazione.name + ".parziale")
    try:
        with tempfile.TemporaryDirectory() as temporanea:
            codice = Path(temporanea) / "Codice.zip"
            git(radice, "archive", "--format=zip", "--prefix=sapd-boss/", f"--output={codice}", commit)
            with zipfile.ZipFile(provvisorio, "w", compression=zipfile.ZIP_DEFLATED) as archivio:
                for nome_interno, sorgente in documenti.items():
                    archivio.write(sorgente, f"{cartella}/{nome_interno}")
                archivio.write(codice, f"{cartella}/Codice.zip")
                archivio.writestr(f"{cartella}/Repository.txt", testo_repository(commit, data))
    except BaseException:
        provvisorio.unlink(missing_ok=True)  # lo zip incompleto non serve; l'errore prosegue
        raise
    provvisorio.replace(destinazione)
    return destinazione


def main() -> None:
    """Legge gli argomenti, costruisce lo zip e ne stampa il contenuto."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path("."), help="cartella del repository")
    parser.add_argument("--relazione", type=Path, required=True, help="PDF della relazione")
    parser.add_argument("--presentazione", type=Path, required=True, help="file .pptx")
    parser.add_argument("--video", type=Path, required=True, help="video demo")
    parser.add_argument("--portavoce", required=True, help="cognome del portavoce")
    parser.add_argument("--uscita", type=Path, default=Path(".."), help="cartella dello zip")
    parser.add_argument("--commit", default="HEAD", help="commit da consegnare (predefinito HEAD)")
    parser.add_argument(
        "--consenti-modifiche", action="store_true",
        help="non fermarsi se ci sono modifiche non salvate ai file tracciati",
    )
    argomenti = parser.parse_args()
    zip_scritto = prepara(
        argomenti.root, argomenti.relazione, argomenti.presentazione, argomenti.video,
        argomenti.portavoce, argomenti.uscita, argomenti.commit, argomenti.consenti_modifiche,
    )
    with zipfile.ZipFile(zip_scritto) as archivio:
        for voce in archivio.infolist():
            print(f"{voce.file_size:>12}  {voce.filename}")
    print(f"scritto {zip_scritto}")


if __name__ == "__main__":
    main()
