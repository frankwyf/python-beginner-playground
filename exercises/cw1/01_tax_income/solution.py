def tax_to_income(tax_amount: float) -> float:
    if tax_amount < 0:
        raise ValueError("tax_amount must be non-negative")
    if tax_amount == 0:
        return 12500.0
    if tax_amount <= 7500:
        return 12500 + tax_amount / 0.2
    if tax_amount <= 47500:
        return 50000 + (tax_amount - 7500) / 0.4
    return 150000 + (tax_amount - 47500) / 0.45


if __name__ == "__main__":
    for value in [0, 7500, 47500, 52000]:
        print(value, "->", tax_to_income(value))
