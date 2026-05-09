def tax_to_income(tax_amount: float) -> float:
    # TODO: validate input and implement all 4 tax bands
    raise NotImplementedError


if __name__ == "__main__":
    for value in [0, 7500, 47500, 52000]:
        print(value, "->", tax_to_income(value))
