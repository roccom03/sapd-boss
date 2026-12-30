"""Configurazione di Sphinx per la documentazione del codice di BOSS bench."""
import sys
from pathlib import Path

# Rende importabile il pacchetto in src/ senza doverlo installare
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

project = "BOSS bench"
author = "Gruppo BOSS"
language = "it"

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
    "sphinx.ext.intersphinx",
]
intersphinx_mapping = {"python": ("https://docs.python.org/3", None)}

autodoc_member_order = "bysource"
autodoc_typehints = "description"
# Per costruire la documentazione non serve installare le librerie più pesanti.
autodoc_mock_imports = ["torch", "torchvision", "torchmetrics", "ultralytics", "imagecorruptions", "cv2"]

exclude_patterns = ["_build"]
html_theme = "alabaster"
