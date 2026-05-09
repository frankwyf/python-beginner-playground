import unittest

from beginner_playground.basics import count_most_common_items, tax_to_income


class TestBasics(unittest.TestCase):
    def test_tax_to_income(self):
        self.assertAlmostEqual(tax_to_income(0), 12500.0)
        self.assertAlmostEqual(tax_to_income(7500), 50000.0)
        self.assertAlmostEqual(tax_to_income(47500), 150000.0)

    def test_count_most_common_items(self):
        result = count_most_common_items("apple, banana, apple, pear")
        self.assertEqual(result, [["apple", 2]])


if __name__ == "__main__":
    unittest.main()
