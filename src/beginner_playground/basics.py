"""Core beginner exercises with cleaned, reusable functions."""

from collections import Counter


def tax_to_income(tax_amount: float) -> float:
    """Convert yearly tax amount back to estimated annual income.

    Tax bands follow the exercise logic:
    - 0 to 7,500 taxed at 20%
    - 7,500 to 47,500 taxed at 40%
    - above 47,500 taxed at 45%
    """
    if tax_amount < 0:
        raise ValueError("tax_amount must be non-negative")

    if tax_amount == 0:
        return 12500.0
    if tax_amount <= 7500:
        return 12500 + tax_amount / 0.2
    if tax_amount <= 47500:
        return 50000 + (tax_amount - 7500) / 0.4
    return 150000 + (tax_amount - 47500) / 0.45


def count_most_common_items(raw: str) -> list[list[str | int]]:
    """Count comma-separated items and return the highest-frequency items.

    Example:
        "apple,banana,apple" -> [["apple", 2]]
    """
    items = [part.strip() for part in raw.split(",") if part.strip()]
    if not items:
        return []

    counts = Counter(items)
    highest = max(counts.values())
    return [[name, count] for name, count in counts.items() if count == highest]
