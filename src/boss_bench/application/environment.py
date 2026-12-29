"""Dati dell'ambiente che ogni esecuzione registra: commit, versioni e semi (RNF1, RNF6)."""

from __future__ import annotations

import hashlib
import json
import platform
import random
import subprocess
from importlib import metadata
from pathlib import Path
from typing import Any

import numpy as np
import torch

#: Pacchetti di cui si registra la versione in ogni esecuzione (nomi di distribuzione PyPI).
TRACKED_PACKAGES = (
    "boss-bench",
    "numpy",
    "torch",
    "torchvision",
    "ultralytics",
    "pillow",
    "torchmetrics",
    "pycocotools",
    "imagecorruptions",
    "scipy",
    "pyyaml",
)

#: Suffisso del commit quando il codice o le configurazioni hanno modifiche non registrate.
DIRTY_SUFFIX = "-dirty"

#: File e cartelle, relativi alla radice del repository, da cui dipendono i risultati: solo
#: una loro modifica non registrata rende "sporco" il commit di un'esecuzione.
CODE_PATHS = ("src", "configs", "pyproject.toml", "requirements.txt")


def git_commit(root: str | Path) -> str:
    """Restituisce il commit Git del codice, con :data:`DIRTY_SUFFIX` se ci sono modifiche.

    Si guardano solo i file di :data:`CODE_PATHS`, cioè codice, configurazioni e dipendenze,
    compresi quelli nuovi non ancora aggiunti a Git (per esempio una tabella di classi in
    ``configs/class_maps/``): il registro e i risultati che il banco scrive in ``results/``
    durante un batch, la documentazione e il grafo del codice non rendono "sporco" il commit.

    Args:
        root: Una cartella del repository.

    Returns:
        L'hash completo del commit, per esempio ``28ad670a...``, eventualmente con suffisso.

    Raises:
        RuntimeError: Se Git non è disponibile o ``root`` non è in un repository.
    """
    def run(*args: str) -> str:
        try:
            done = subprocess.run(
                ["git", *args], cwd=root, capture_output=True, text=True, check=True
            )
        except FileNotFoundError as error:
            raise RuntimeError("git non è installato: serve per registrare il commit (RNF6)") from error
        except subprocess.CalledProcessError as error:
            raise RuntimeError(f"git {' '.join(args)} fallito in {root}: {error.stderr.strip()}") from error
        return done.stdout.strip()

    commit = run("rev-parse", "HEAD")
    dirty = run("status", "--porcelain", "--", *(f":(top){p}" for p in CODE_PATHS))
    return commit + (DIRTY_SUFFIX if dirty else "")


def library_versions(packages: tuple[str, ...] = TRACKED_PACKAGES) -> dict[str, str]:
    """Restituisce le versioni di Python e dei pacchetti installati.

    Args:
        packages: Nomi di distribuzione dei pacchetti.

    Returns:
        Da nome a versione, con ``python`` per primo.

    Raises:
        RuntimeError: Se un pacchetto non è installato.
    """
    versions = {"python": platform.python_version()}
    for name in packages:
        try:
            versions[name] = metadata.version(name)
        except metadata.PackageNotFoundError as error:
            raise RuntimeError(f"pacchetto {name!r} non installato: impossibile registrarne la versione") from error
    return versions


def processor_name() -> str:
    """Nome del processore, per accompagnare le misure di tempo (RNF10).

    Returns:
        Su Linux il ``model name`` di ``/proc/cpuinfo``, altrove :func:`platform.processor`.

    Raises:
        RuntimeError: Se il sistema non dice quale processore ha.
    """
    cpuinfo = Path("/proc/cpuinfo")
    if cpuinfo.is_file():
        for line in cpuinfo.read_text(encoding="utf-8", errors="replace").splitlines():
            key, _, value = line.partition(":")
            if key.strip() == "model name" and value.strip():
                return value.strip()
    name = platform.processor().strip()
    if not name:
        raise RuntimeError("il sistema non indica il nome del processore")
    return name


def config_hash(config: dict[str, Any]) -> str:
    """Calcola lo SHA-256 di una configurazione in forma canonica (chiavi ordinate, JSON).

    Args:
        config: Configurazione serializzabile in JSON.

    Returns:
        L'hash esadecimale; due configurazioni uguali hanno lo stesso hash in ogni ordine
        delle chiavi.
    """
    text = json.dumps(config, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def seed_everything(seed: int) -> None:
    """Fissa i semi di ``random``, NumPy e PyTorch (RNF1).

    Args:
        seed: Seme, ``>= 0``.

    Raises:
        ValueError: Se il seme è negativo.
    """
    if seed < 0:
        raise ValueError(f"il seme deve essere >= 0, trovato {seed}")
    random.seed(seed)
    np.random.seed(seed % 2**32)
    torch.manual_seed(seed)
