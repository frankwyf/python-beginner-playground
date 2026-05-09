import csv
from matplotlib import pyplot as plt


def show_lineplot(csvfile):
    with open(csvfile, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))

    gender_idx = 1
    class_idx = len(rows[0]) - 1

    pos_male = pos_female = neg_male = neg_female = 0
    for row in rows[1:]:
        if row[gender_idx] == "Male" and row[class_idx] == "Positive":
            pos_male += 1
        if row[gender_idx] == "Female" and row[class_idx] == "Positive":
            pos_female += 1
        if row[gender_idx] == "Male" and row[class_idx] == "Negative":
            neg_male += 1
        if row[gender_idx] == "Female" and row[class_idx] == "Negative":
            neg_female += 1

    x = ["Positive", "Negative"]
    male = [pos_male, neg_male]
    female = [pos_female, neg_female]

    plt.plot(x, male, marker="o", label="Male")
    plt.plot(x, female, marker="o", label="Female")
    plt.legend()
    plt.tight_layout()
    plt.show()
