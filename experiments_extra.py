# experiments_extra.py - run with:  python experiments_extra.py
# Experiment A: weighted A* (weight sweep).      -> results_weighted.csv
# Experiment B: maze maps (Greedy trap test).    -> results_maze.csv
import csv
import time
from grid import generate_grid, generate_maze
from algorithms import bfs, ucs, greedy, astar, weighted_astar
from heuristics import zero, euclidean, manhattan, manhattan_x2

MAPS = 30
WEIGHTS = [1, 1.5, 2, 3, 5]


def experiment_weighted():
    rows = []
    for max_cost in (1, 5):
        for weight in WEIGHTS:
            print("Weighted A*: max_cost =", max_cost, " weight =", weight)
            solved = seed = 0
            while solved < MAPS:
                grid, start, goal = generate_grid(40, 40, 0.2, max_cost, seed)
                seed += 1
                optimal = ucs(grid, start, goal)[1]
                if optimal is None:
                    continue
                solved += 1
                path, cost, expanded, order = weighted_astar(grid, start, goal, manhattan, weight)
                rows.append([max_cost, weight, seed - 1, expanded, cost, optimal,
                             round(100.0 * (cost - optimal) / optimal, 3),
                             cost <= weight * optimal])
    with open("results_weighted.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["max_cost", "weight", "seed", "expanded", "cost", "optimal_cost",
                    "gap_pct", "within_bound"])
        w.writerows(rows)
    print("Saved", len(rows), "rows to results_weighted.csv")


ALGORITHMS = [
    ("BFS", bfs, None), ("UCS", ucs, None), ("Greedy-Manhattan", greedy, manhattan),
    ("A*-h0", astar, zero), ("A*-Euclidean", astar, euclidean),
    ("A*-Manhattan", astar, manhattan), ("A*-2xManhattan", astar, manhattan_x2),
]


def experiment_maze():
    rows = []
    for size in (11, 21, 31, 41, 61):
        print("Maze size", size)
        for seed in range(MAPS):
            grid, start, goal = generate_maze(size, 5, 0.1, seed)
            optimal = ucs(grid, start, goal)[1]
            for name, func, h in ALGORITHMS:
                t0 = time.perf_counter()
                path, cost, expanded, order = func(grid, start, goal, h)
                ms = (time.perf_counter() - t0) * 1000
                rows.append([size, seed, name, expanded, cost, optimal,
                             round(100.0 * (cost - optimal) / optimal, 3), round(ms, 4)])
    with open("results_maze.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["size", "seed", "algorithm", "expanded", "cost", "optimal_cost",
                    "gap_pct", "runtime_ms"])
        w.writerows(rows)
    print("Saved", len(rows), "rows to results_maze.csv")


if __name__ == "__main__":
    experiment_weighted()
    experiment_maze()
