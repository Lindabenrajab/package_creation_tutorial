"""
string_ops
~~~~~~~~~~

Fonctions de manipulation de chaînes de caractères.
Chaque fonction utilise le typage fort (type hints) et des docstrings.
"""


def reverse_string(s: str) -> str:
    """
    Inverse la chaîne de caractères donnée.

    Args:
        s (str): La chaîne à inverser.

    Returns:
        str: La chaîne inversée.

    Examples:
        >>> reverse_string("hello")
        'olleh'
        >>> reverse_string("python")
        'nohtyp'
        >>> reverse_string("")
        ''
    """
    return s[::-1]


def count_vowels(s: str) -> int:
    """
    Compte le nombre de voyelles dans la chaîne donnée.

    Args:
        s (str): La chaîne à analyser.

    Returns:
        int: Le nombre de voyelles (a, e, i, o, u — majuscules et minuscules).

    Examples:
        >>> count_vowels("hello")
        2
        >>> count_vowels("AEIOU")
        5
        >>> count_vowels("rhythm")
        0
    """
    vowels: str = "aeiouAEIOU"
    return sum(1 for char in s if char in vowels)


def capitalize_words(s: str) -> str:
    """
    Met en majuscule la première lettre de chaque mot dans la chaîne donnée.

    Args:
        s (str): La chaîne à transformer.

    Returns:
        str: Une nouvelle chaîne avec chaque mot capitalisé.

    Examples:
        >>> capitalize_words("hello world")
        'Hello World'
        >>> capitalize_words("python programming is fun")
        'Python Programming Is Fun'
        >>> capitalize_words("")
        ''
    """
    return " ".join(word.capitalize() for word in s.split())
