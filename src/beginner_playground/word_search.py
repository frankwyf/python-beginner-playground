"""Simple word-search solver supporting 8 directions."""

Grid = list[list[str]]
Path = list[tuple[int, int]]


_DIRECTIONS = [
    (-1, -1),
    (-1, 0),
    (-1, 1),
    (0, -1),
    (0, 1),
    (1, -1),
    (1, 0),
    (1, 1),
]


def _in_bounds(grid: Grid, row: int, col: int) -> bool:
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])


def find_word_paths(grid: Grid, word: str) -> list[Path]:
    """Find all paths where `word` appears in straight lines.

    Coordinates are zero-based as (row, col).
    """
    if not word:
        return []

    target = word.upper()
    paths: list[Path] = []

    for row in range(len(grid)):
        for col in range(len(grid[0])):
            if grid[row][col].upper() != target[0]:
                continue

            for dr, dc in _DIRECTIONS:
                current_path: Path = [(row, col)]
                rr, cc = row, col
                matched = True

                for index in range(1, len(target)):
                    rr += dr
                    cc += dc
                    if not _in_bounds(grid, rr, cc):
                        matched = False
                        break
                    if grid[rr][cc].upper() != target[index]:
                        matched = False
                        break
                    current_path.append((rr, cc))

                if matched:
                    paths.append(current_path)

    return paths
