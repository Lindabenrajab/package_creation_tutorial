"""
package_creation_tutorial
~~~~~~~~~~~~~~~~~~~~~~~~~

Un package Python de démonstration.
Expose les fonctions publiques directement depuis le package.

Exemple d'utilisation::

    from package_creation_tutorial import reverse_string
    reverse_string("hello")  # "olleh"

"""

from package_creation_tutorial.string_ops import (
    capitalize_words,
    count_vowels,
    reverse_string,
)

__version__ = "0.1.0"
__author__ = "Hadrien Mariaccia"
__all__ = ["reverse_string", "count_vowels", "capitalize_words"]
