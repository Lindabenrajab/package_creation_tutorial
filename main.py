"""
main.py
~~~~~~~

Script de démonstration du package package_creation_tutorial.
Ce fichier n'est PAS distribué avec le package (il est hors de src/).
Il sert uniquement à tester le package localement.

Lancer avec :
    python main.py
ou :
    poetry run python main.py
"""

from package_creation_tutorial.string_ops import (
    capitalize_words,
    count_vowels,
    reverse_string,
)


def main() -> None:
    """Fonction principale — démontre les opérations sur les chaînes."""
    test_string: str = "hello world"

    print("=" * 40)
    print("  Démonstration du package")
    print("=" * 40)
    print(f"Chaîne originale : {test_string}")
    print(f"Inversée         : {reverse_string(test_string)}")
    print(f"Nb de voyelles   : {count_vowels(test_string)}")
    print(f"Capitalisée      : {capitalize_words(test_string)}")
    print("=" * 40)

    print("\nHi! PARIS")


if __name__ == "__main__":
    main()
