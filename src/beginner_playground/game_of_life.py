"""Conway's Game of Life implementation for beginners."""

from copy import deepcopy

Grid = list[list[int]]


def _neighbors(grid: Grid, row: int, col: int) -> int:
    count = 0
    row_count = len(grid)
    col_count = len(grid[0])

    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            rr, cc = row + dr, col + dc
            if 0 <= rr < row_count and 0 <= cc < col_count:
                count += grid[rr][cc]
    return count


def evolve(grid: Grid) -> Grid:
    """Advance the grid by one generation."""
    next_grid: Grid = []

    for row in range(len(grid)):
        next_row: list[int] = []
        for col in range(len(grid[0])):
            alive_neighbors = _neighbors(grid, row, col)
            if grid[row][col] == 1:
                next_row.append(1 if alive_neighbors in (2, 3) else 0)
            else:
                next_row.append(1 if alive_neighbors == 3 else 0)
        next_grid.append(next_row)

    return next_grid


def run_cycles(grid: Grid, cycles: int) -> Grid:
    """Run Game of Life for a number of cycles and return final grid."""
    if cycles < 0:
        raise ValueError("cycles must be non-negative")

    state = deepcopy(grid)
    for _ in range(cycles):
        state = evolve(state)
    return state
