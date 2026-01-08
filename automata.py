import random
import sys
import time
from collections import Counter
from typing import List

from export_html import export_html

# =====================
# Tile States
# =====================

EMPTY = 0
WALL = 1
TREE = 2
WATER = 3
GRASS = 4
MOUNTAIN = 5

TILE_SYMBOLS = {
    EMPTY: " ",
    WALL: "#",
    TREE: "T",
    WATER: "~",
    GRASS: ".",
    MOUNTAIN: "^",
}

# =====================
# Cellular Automata
# =====================

def get_neighbors(grid: List[List[int]], r: int, c: int) -> List[int]:
    rows, cols = len(grid), len(grid[0])
    neighbors = []

    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                neighbors.append(grid[nr][nc])

    return neighbors


def apply_rules(cell: int, neighbors: List[int]) -> int:
    counts = Counter(neighbors)

    if cell == GRASS and counts[WATER] >= 3:
        return WATER

    if cell == GRASS and counts[TREE] >= 4:
        return TREE

    if cell == TREE and counts[TREE] <= 1:
        return GRASS

    if cell == MOUNTAIN:
        return MOUNTAIN

    if cell == WALL:
        return WALL

    return cell


def step(grid: List[List[int]]) -> List[List[int]]:
    rows, cols = len(grid), len(grid[0])
    new_grid = [[0] * cols for _ in range(rows)]

    for r in range(rows):
        for c in range(cols):
            neighbors = get_neighbors(grid, r, c)
            new_grid[r][c] = apply_rules(grid[r][c], neighbors)

    return new_grid


# =====================
# Rendering (text only)
# =====================

def grid_to_text(grid: List[List[int]]) -> str:
    return "\n".join(
        "".join(TILE_SYMBOLS[cell] for cell in row)
        for row in grid
    )


# =====================
# CLI
# =====================

def parse_args():
    rows = int(sys.argv[1]) if len(sys.argv) > 1 else 20
    cols = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    steps = int(sys.argv[3]) if len(sys.argv) > 3 else 255
    delay = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05

    if len(sys.argv) > 5:
        random.seed(int(sys.argv[5]))

    return rows, cols, steps, delay


# =====================
# Run
# =====================

ROWS, COLS, STEPS, DELAY = parse_args()

grid = [
    [random.randint(0, 5) for _ in range(COLS)]
    for _ in range(ROWS)
]

frames = []

for _ in range(STEPS):
    text = grid_to_text(grid)
    frames.append(text)

    print(text)
    print("-" * COLS)
    time.sleep(DELAY)

    grid = step(grid)

export_html(frames, DELAY)
print("\nHTML exported to automata.html")
