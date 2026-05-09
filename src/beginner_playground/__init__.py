"""Beginner-friendly Python practice modules."""

from .basics import count_most_common_items, tax_to_income
from .cipher import caesar_cipher, extended_vigenere
from .csv_tools import CSVInspector, summarise_numeric_column
from .game_of_life import evolve, run_cycles
from .word_search import find_word_paths

__all__ = [
    "tax_to_income",
    "count_most_common_items",
    "caesar_cipher",
    "extended_vigenere",
    "CSVInspector",
    "summarise_numeric_column",
    "evolve",
    "run_cycles",
    "find_word_paths",
]
