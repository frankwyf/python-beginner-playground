import unittest

from beginner_playground.game_of_life import run_cycles
from beginner_playground.word_search import find_word_paths


class TestWordSearchAndLife(unittest.TestCase):
    def test_word_search(self):
        puzzle = [
            ["R", "U", "N"],
            ["A", "R", "E"],
            ["D", "O", "G"],
        ]
        paths = find_word_paths(puzzle, "run")
        self.assertTrue(any(path == [(0, 0), (0, 1), (0, 2)] for path in paths))

    def test_game_of_life_still_life(self):
        block = [
            [0, 0, 0, 0],
            [0, 1, 1, 0],
            [0, 1, 1, 0],
            [0, 0, 0, 0],
        ]
        result = run_cycles(block, 5)
        self.assertEqual(result, block)


if __name__ == "__main__":
    unittest.main()
