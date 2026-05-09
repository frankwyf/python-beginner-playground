import csv


class CSVInspector:
    def __init__(self, csvfile):
        with open(csvfile, "r", encoding="utf-8") as f:
            reader = csv.reader(f)
            self.rows = list(reader)
        self.header = self.rows[0] if self.rows else []
        self.data = self.rows[1:] if len(self.rows) > 1 else []

    def get_header(self):
        return self.header if self.header else "No header"

    def get_dimension(self):
        return [len(self.data), len(self.header)]

    def count_instances(self, column_heading, value):
        headers = [h.lower() for h in self.header]
        if column_heading.lower() not in headers:
            return "Given heading not found"
        idx = headers.index(column_heading.lower())
        return sum(1 for row in self.data if row[idx].lower() == value.lower())

    def total_missing(self):
        miss = {"", "NA", "?"}
        return sum(1 for row in self.data if any(cell in miss for cell in row))
