Grid = list[list[str]]
Path = list[tuple[int, int]]

DIRECTIONS = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
]


def find_word_paths(grid: Grid, word: str) -> list[Path]:
    if not word:
        return []

    target = word.upper()
    out: list[Path] = []

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c].upper() != target[0]:
                continue

            for dr, dc in DIRECTIONS:
                rr, cc = r, c
                path: Path = [(r, c)]
                ok = True
                for i in range(1, len(target)):
                    rr += dr
                    cc += dc
                    if not (0 <= rr < len(grid) and 0 <= cc < len(grid[0])):
                        ok = False
                        break
                    if grid[rr][cc].upper() != target[i]:
                        ok = False
                        break
                    path.append((rr, cc))
                if ok:
                    out.append(path)

    return out
