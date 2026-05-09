"""Beginner plotting helpers that work with generic CSV files."""

from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from matplotlib import pyplot as plt


def _read_csv_rows(csv_path: str | Path) -> tuple[list[str], list[list[str]]]:
    path = Path(csv_path)
    with path.open("r", newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle))

    if not rows:
        raise ValueError("CSV file is empty")

    return rows[0], rows[1:]


def plot_column_frequency(
    csv_path: str | Path,
    column_heading: str,
    output_path: str | Path,
    title: str = "Column Frequency",
) -> Path:
    """Create and save a bar chart for a categorical column."""
    header, rows = _read_csv_rows(csv_path)
    header_lower = [h.lower() for h in header]
    heading_lower = column_heading.lower()

    if heading_lower not in header_lower:
        raise KeyError(f"column not found: {column_heading}")

    idx = header_lower.index(heading_lower)
    values = [row[idx] for row in rows if idx < len(row)]
    counts = Counter(values)

    labels = sorted(counts.keys())
    frequencies = [counts[label] for label in labels]

    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=120)
    ax.bar(labels, frequencies, color="#e67e22", edgecolor="#2c3e50")
    ax.set_title(title)
    ax.set_xlabel(column_heading)
    ax.set_ylabel("Count")
    ax.grid(axis="y", linestyle=":", linewidth=0.8)
    fig.tight_layout()

    output = Path(output_path)
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)
    return output
