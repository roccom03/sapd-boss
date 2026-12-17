"""Configurazione di Sphinx per la documentazione del codice di BOSS bench."""
import sys
from pathlib import Path

# Rende importabile il pacchetto in src/ senza doverlo installare
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src"))

project = "BOSS bench"
author = "Gruppo BOSS"
language = "it"

extensions = [
    "sphinx.ext.autodoc",      # documentazione dai docstring
    "sphinx.ext.napoleon",     # docstring in stile Google/NumPy
    "sphinx.ext.viewcode",     # link al codice sorgente
    "sphinx.ext.intersphinx",  # collegamenti alla documentazione di Python
]
intersphinx_mapping = {"python": ("https://docs.python.org/3", None)}

autodoc_member_order = "bysource"
autodoc_typehints = "description"
# I moduli che richiedono librerie pesanti non devono essere installate per costruire la documentazione
autodoc_mock_imports = ["torch", "torchvision", "torchmetrics", "ultralytics", "imagecorruptions", "cv2"]

exclude_patterns = ["_build"]
html_theme = "alabaster"
