import os
import sys

# Permet à Sphinx de trouver et importer le package
sys.path.insert(0, os.path.abspath("../src"))

# -- Informations du projet --------------------------------------------------
project = "package_creation_tutorial"
copyright = "2024, Hadrien Mariaccia"
author = "Hadrien Mariaccia"
release = "0.1.0"

# -- Configuration générale --------------------------------------------------
extensions = [
    "sphinx.ext.autodoc",    # génère la doc depuis les docstrings
    "sphinx.ext.viewcode",   # ajoute des liens vers le code source
    "sphinx.ext.napoleon",   # support des docstrings Google/NumPy style
    "sphinx.ext.githubpages",
]

templates_path = ["_templates"]
exclude_patterns = []
language = "fr"

# -- Options HTML ------------------------------------------------------------
html_theme = "sphinx_rtd_theme"
html_static_path = ["_static"]
