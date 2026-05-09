import csv
from collections import Counter

from matplotlib import pyplot as plt


def bar_chart_occurrences(csvfile, column_heading):
    with open(csvfile, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    header = [h.lower() for h in rows[0]]
    idx = header.index(column_heading.lower())
    values = [row[idx] for row in rows[1:]]
    counts = Counter(values)

    labels = sorted(counts)
    ys = [counts[label] for label in labels]
    plt.figure(figsize=(8, 4))
    plt.bar(labels, ys)
    plt.xticks(rotation=30)
    plt.title(column_heading)
    plt.tight_layout()
    plt.show()


def scatter_plot_xy(csvfile, x_heading, y_heading):
    with open(csvfile, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    header = [h.lower() for h in rows[0]]
    x_idx = header.index(x_heading.lower())
    y_idx = header.index(y_heading.lower())

    xs = []
    ys = []
    for row in rows[1:]:
        try:
            xs.append(float(row[x_idx]))
            ys.append(float(row[y_idx]))
        except ValueError:
            continue

    plt.figure(figsize=(6, 4))
    plt.scatter(xs, ys, alpha=0.6)
    plt.xlabel(x_heading)
    plt.ylabel(y_heading)
    plt.tight_layout()
    plt.show()
