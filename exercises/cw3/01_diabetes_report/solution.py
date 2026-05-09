import csv


def create_report(csvfile, htmlfile):
    with open(csvfile, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))

    header = rows[0]
    data = rows[1:]
    class_idx = len(header) - 1

    out = ["<html><body><table border='1'>"]
    out.append("<tr><th>Attribute</th><th>Yes+Pos</th><th>No+Pos</th><th>Yes+Neg</th><th>No+Neg</th></tr>")

    for col in range(2, class_idx):
        yp = np = yn = nn = 0
        for row in data:
            if row[col] == "Yes" and row[class_idx] == "Positive":
                yp += 1
            if row[col] == "No" and row[class_idx] == "Positive":
                np += 1
            if row[col] == "Yes" and row[class_idx] == "Negative":
                yn += 1
            if row[col] == "No" and row[class_idx] == "Negative":
                nn += 1
        out.append(f"<tr><td>{header[col]}</td><td>{yp}</td><td>{np}</td><td>{yn}</td><td>{nn}</td></tr>")

    out.append("</table></body></html>")

    with open(htmlfile, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
