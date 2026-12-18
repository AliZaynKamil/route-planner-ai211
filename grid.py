# grid.py - map generation
# grid[r][c] = 0 means blocked, 1..max_cost means the cost of entering that cell
import random


def generate_grid(rows, cols, density, max_cost, seed):
    rng = random.Random(seed)          # fixed seed -> same map every time
    grid = []
    for r in range(rows):
        row = []
        for c in range(cols):
            if rng.random() < density:
                row.append(0)          # wall
            else:
                row.append(rng.randint(1, max_cost))
        grid.append(row)

    start = (0, 0)
    goal = (rows - 1, cols - 1)
    # make sure start and goal are never walls
    for (r, c) in (start, goal):
        if grid[r][c] == 0:
            grid[r][c] = rng.randint(1, max_cost)
    return grid, start, goal


def get_neighbors(grid, cell):
    # returns a list of (neighbor, step_cost) for up, down, left, right
    r, c = cell
    result = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
            if grid[nr][nc] > 0:
                result.append(((nr, nc), grid[nr][nc]))
    return result


def generate_maze(size, max_cost, loop_fraction, seed):
    # Maze made with the recursive backtracker (depth-first carving).
    # size must be odd. Start = top-left, goal = bottom-right.
    # loop_fraction: share of extra walls removed, so there is more than one route.
    rng = random.Random(seed)
    grid = [[0] * size for _ in range(size)]
    grid[0][0] = 1
    stack = [(0, 0)]
    while stack:
        r, c = stack[-1]
        choices = []
        for dr, dc in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < size and 0 <= nc < size and grid[nr][nc] == 0:
                choices.append((dr, dc))
        if choices:
            dr, dc = rng.choice(choices)
            grid[r + dr // 2][c + dc // 2] = 1      # knock down the wall between
            grid[r + dr][c + dc] = 1                # open the next cell
            stack.append((r + dr, c + dc))
        else:
            stack.pop()                             # dead end: backtrack

    # remove some extra walls to create loops
    for r in range(1, size - 1):
        for c in range(1, size - 1):
            if grid[r][c] == 0 and (r + c) % 2 == 1:
                horizontal = grid[r][c - 1] > 0 and grid[r][c + 1] > 0
                vertical = grid[r - 1][c] > 0 and grid[r + 1][c] > 0
                if (horizontal or vertical) and rng.random() < loop_fraction:
                    grid[r][c] = 1

    # give every open cell a random cost
    for r in range(size):
        for c in range(size):
            if grid[r][c] > 0:
                grid[r][c] = rng.randint(1, max_cost)
    return grid, (0, 0), (size - 1, size - 1)
