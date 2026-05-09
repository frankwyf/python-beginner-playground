import csv


def create_html_table(title, csvfile, htmlfile):
    with open(csvfile, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))

    sums = [0, 0, 0]
    count = 0
    body_rows = []
    for row in rows[1:]:
        body_rows.append("<tr>" + "".join(f"<td>{x}</td>" for x in row) + "</tr>")
        for i in range(3):
            sums[i] += int(row[i])
        count += 1

    means = [round(v / count, 2) for v in sums]

    html = ["<html><body>", f"<h1>{title}</h1>", "<table border='1'>"]
    html.append("<tr><th>Staff</th><th>Student</th><th>Other</th></tr>")
    html.extend(body_rows)
    html.append(f"<tr><td><b>{means[0]}</b></td><td><b>{means[1]}</b></td><td><b>{means[2]}</b></td></tr>")
    html.append("</table></body></html>")

    with open(htmlfile, "w", encoding="utf-8") as f:
        f.write("\n".join(html))
