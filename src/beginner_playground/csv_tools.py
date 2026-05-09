"""CSV helper utilities adapted from the coursework `Leopard` class."""

from __future__ import annotations

import csv
from pathlib import Path


class CSVInspector:
    """Read a CSV file and expose simple data-quality helpers."""

    def __init__(self, csv_path: str | Path) -> None:
        self.csv_path = Path(csv_path)
        if not self.csv_path.exists():
            raise FileNotFoundError(self.csv_path)

        with self.csv_path.open("r", newline="", encoding="utf-8") as handle:
            reader = csv.reader(handle)
            self._rows = list(reader)

        self._header = self._rows[0] if self._rows else []
        self._data = self._rows[1:] if len(self._rows) > 1 else []

    @property
    def header(self) -> list[str]:
        return self._header

    def get_dimension(self) -> list[int]:
        return [len(self._data), len(self._header)]

    def count_instances(self, column_heading: str, value: str) -> int:
        target = column_heading.lower()
        header_lower = [col.lower() for col in self._header]

        if target not in header_lower:
            raise KeyError(f"column not found: {column_heading}")

        column_index = header_lower.index(target)
        value_lower = value.lower()
        return sum(1 for row in self._data if row[column_index].lower() == value_lower)

    def total_missing_rows(self) -> int:
        missing_tokens = {"", "na", "?"}
        count = 0
        for row in self._data:
            has_missing = any(cell.strip().lower() in missing_tokens for cell in row)
            if has_missing:
                count += 1
        return count


def summarise_numeric_column(file_path: str | Path, column_index: int) -> list[float]:
    """Return [max, min, sum, count, mean] for a numeric column."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(path)

    values: list[float] = []
    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line = line.strip()
            if not line:
                continue
            parts = line.split()
            if column_index >= len(parts):
                continue
            try:
                values.append(float(parts[column_index]))
            except ValueError:
                continue

    if not values:
        raise ValueError("no numeric data found for the selected column")

    total = sum(values)
    count = len(values)
    mean = round(total / count, 2)
    return [max(values), min(values), total, count, mean]
