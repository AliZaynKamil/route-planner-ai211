# experiments.py - run with:  python experiments.py
# Varies ONE factor at a time around a baseline and saves results.csv
import csv
import time
from grid import generate_grid
from algorithms import bfs, ucs, greedy, astar
from heuristics import zero, euclidean, manhattan, manhattan_x2

MAPS_PER_SETTING = 30
BASELINE = {"size": 30, "density": 0.2, "max_cost": 5}
SWEEPS = {
    "size": [10, 20, 30, 50, 70],
    "density": [0.0, 0.1, 0.2, 0.3, 0.35],
    "max_cost": [1, 3, 5, 10, 20],
}

# (name, function, heuristic)
ALGORITHMS = [
    ("BFS", bfs, None),
    ("UCS", ucs, None),
    ("Greedy-Manhattan", greedy, manhattan),
    ("A*-h0", astar, zero),
    ("A*-Euclidean", astar, euclidean),
    ("A*-Manhattan", astar, manhattan),
    ("A*-2xManhattan", astar, manhattan_x2),
]


def run_setting(factor, value, rows):
    settings = dict(BASELINE)
    settings[factor] = value
    solved = 0
    seed = 0
    while solved < MAPS_PER_SETTING and seed < 5000:
        grid, start, goal = generate_grid(settings["size"], settings["size"],
                                          settings["density"], settings["max_cost"], seed)
        seed += 1
        optimal = ucs(grid, start, goal)[1]
        if optimal is None:
            continue                      # skip maps with no path
        solved += 1
        for name, func, h in ALGORITHMS:
            t0 = time.perf_counter()
            path, cost, expanded, order = func(grid, start, goal, h)
            ms = (time.perf_counter() - t0) * 1000
            gap = 100.0 * (cost - optimal) / optimal
            rows.append([factor, value, seed - 1, name, expanded, cost, optimal,
                         round(gap, 3), cost == optimal, round(ms, 4)])


def main():
    rows = []
    for factor in SWEEPS:
        for value in SWEEPS[factor]:
            print("Running", factor, "=", value)
            run_setting(factor, value, rows)
    with open("results.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["factor", "value", "seed", "algorithm", "expanded", "cost",
                         "optimal_cost", "gap_pct", "is_optimal", "runtime_ms"])
        writer.writerows(rows)
    print("Saved", len(rows), "rows to results.csv")


if __name__ == "__main__":
    main()
