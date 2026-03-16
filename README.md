# package-creation-tutorial

[![Unit Tests](https://github.com/YOUR_USERNAME/package_creation_tutorial/actions/workflows/tests.yaml/badge.svg)](https://github.com/YOUR_USERNAME/package_creation_tutorial/actions/workflows/tests.yaml)
[![Documentation](https://github.com/YOUR_USERNAME/package_creation_tutorial/actions/workflows/sphinx_doc.yaml/badge.svg)](https://github.com/YOUR_USERNAME/package_creation_tutorial/actions/workflows/sphinx_doc.yaml)

Un package Python de démonstration créé lors du **Hi! PARIS Summer School 2024**.

## Installation

```bash
pip install package-creation-tutorial
```

Ou avec Poetry :

```bash
poetry add package-creation-tutorial
```

## Utilisation

```python
from package_creation_tutorial.string_ops import (
    reverse_string,
    count_vowels,
    capitalize_words,
)

print(reverse_string("hello"))        # "olleh"
print(count_vowels("hello world"))    # 3
print(capitalize_words("hello world")) # "Hello World"
```

## Fonctions disponibles

| Fonction | Description | Exemple |
|---|---|---|
| `reverse_string(s)` | Inverse une chaîne | `"hello"` → `"olleh"` |
| `count_vowels(s)` | Compte les voyelles | `"hello"` → `2` |
| `capitalize_words(s)` | Capitalise chaque mot | `"hello world"` → `"Hello World"` |

## Développement

### Prérequis

- Python 3.10+
- [Poetry](https://python-poetry.org/docs/#installation)

### Installation des dépendances

```bash
poetry install
```

### Lancer les tests

```bash
poetry run pytest
```

### Lancer les tests avec couverture de code

```bash
poetry run pytest --cov src/
```

### Linter et formatter (ruff)

```bash
ruff check --fix .
```

### Installer les pre-commit hooks

```bash
pre-commit install
```

### Construire le package

```bash
poetry build
```

### Générer la documentation

```bash
cd docs/
make html
```

La documentation sera accessible dans `docs/build/html/index.html`.

## Publier sur PyPI

```bash
poetry config pypi-token.pypi <your-api-token>
poetry build
poetry publish
```

## Licence

MIT — voir le fichier [LICENSE](LICENSE).
