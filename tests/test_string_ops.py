"""
test_string_ops.py
~~~~~~~~~~~~~~~~~~

Tests unitaires pour le module string_ops.

Lancer avec :
    poetry run pytest
Avec couverture :
    poetry run pytest --cov src/
"""

import unittest

from package_creation_tutorial.string_ops import (
    capitalize_words,
    count_vowels,
    reverse_string,
)


class TestReverseString(unittest.TestCase):
    """Tests pour la fonction reverse_string."""

    def test_reverse_simple(self):
        """Inverse une chaîne simple."""
        self.assertEqual(reverse_string("hello"), "olleh")

    def test_reverse_word(self):
        """Inverse un autre mot."""
        self.assertEqual(reverse_string("python"), "nohtyp")

    def test_reverse_empty(self):
        """Chaîne vide reste vide."""
        self.assertEqual(reverse_string(""), "")

    def test_reverse_palindrome(self):
        """Un palindrome inversé est identique."""
        self.assertEqual(reverse_string("racecar"), "racecar")

    def test_reverse_with_spaces(self):
        """Inverse une chaîne avec espaces."""
        self.assertEqual(reverse_string("hello world"), "dlrow olleh")


class TestCountVowels(unittest.TestCase):
    """Tests pour la fonction count_vowels."""

    def test_count_basic(self):
        """Compte les voyelles dans 'hello'."""
        self.assertEqual(count_vowels("hello"), 2)

    def test_count_uppercase(self):
        """Compte les voyelles majuscules."""
        self.assertEqual(count_vowels("AEIOU"), 5)

    def test_count_no_vowels(self):
        """Aucune voyelle dans 'rhythm'."""
        self.assertEqual(count_vowels("rhythm"), 0)

    def test_count_empty(self):
        """Chaîne vide retourne 0."""
        self.assertEqual(count_vowels(""), 0)

    def test_count_mixed_case(self):
        """Mélange majuscules/minuscules."""
        self.assertEqual(count_vowels("Hello World"), 3)


class TestCapitalizeWords(unittest.TestCase):
    """Tests pour la fonction capitalize_words."""

    def test_capitalize_basic(self):
        """Capitalise une phrase simple."""
        self.assertEqual(capitalize_words("hello world"), "Hello World")

    def test_capitalize_multiple_words(self):
        """Capitalise plusieurs mots."""
        self.assertEqual(
            capitalize_words("python programming is fun"),
            "Python Programming Is Fun",
        )

    def test_capitalize_empty(self):
        """Chaîne vide reste vide."""
        self.assertEqual(capitalize_words(""), "")

    def test_capitalize_already_capitalized(self):
        """Chaîne déjà capitalisée reste inchangée."""
        self.assertEqual(capitalize_words("Hello World"), "Hello World")

    def test_capitalize_all_uppercase(self):
        """Majuscules uniquement → premier caractère majuscule, reste minuscule."""
        self.assertEqual(capitalize_words("HELLO WORLD"), "Hello World")


if __name__ == "__main__":
    unittest.main()
