import unittest
from pathlib import Path

from beginner_playground.csv_tools import CSVInspector, summarise_numeric_column


class TestCSVTools(unittest.TestCase):
    def test_inspector(self):
        csv_path = Path("data/sample_people.csv")
        inspector = CSVInspector(csv_path)
        self.assertEqual(inspector.get_dimension(), [5, 4])
        self.assertEqual(inspector.count_instances("role", "student"), 3)
        self.assertEqual(inspector.total_missing_rows(), 0)

    def test_summarise_numeric_column(self):
        summary = summarise_numeric_column("data/sample_traffic.txt", 0)
        self.assertEqual(summary, [150.0, 100.0, 610.0, 5, 122.0])


if __name__ == "__main__":
    unittest.main()
