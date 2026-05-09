Grid = list[list[int]]


def _neighbors(grid: Grid, row: int, col: int) -> int:
    count = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            rr, cc = row + dr, col + dc
            if 0 <= rr < len(grid) and 0 <= cc < len(grid[0]):
                count += grid[rr][cc]
    return count


def evolve(grid: Grid) -> Grid:
    result: Grid = []
    for r in range(len(grid)):
        row = []
        for c in range(len(grid[0])):
            n = _neighbors(grid, r, c)
            if grid[r][c] == 1:
                row.append(1 if n in (2, 3) else 0)
            else:
                row.append(1 if n == 3 else 0)
        result.append(row)
    return result


def run_cycles(grid: Grid, cycles: int) -> Grid:
    current = [row[:] for row in grid]
    for _ in range(cycles):
        current = evolve(current)
    return current
