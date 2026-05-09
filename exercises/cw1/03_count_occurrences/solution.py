from collections import Counter


def count_most_common_items(raw: str) -> list[list[str | int]]:
    items = [part.strip() for part in raw.split(",") if part.strip()]
    if not items:
        return []

    counts = Counter(items)
    top = max(counts.values())
    return [[name, value] for name, value in counts.items() if value == top]


if __name__ == "__main__":
    print(count_most_common_items("apple, banana, apple, pear"))
