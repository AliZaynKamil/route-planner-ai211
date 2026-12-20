# Comparing Uninformed and Informed Search Algorithms for Route Planning on Weighted Grid Maps

AI-211, Section C1, GIK Institute

Team members:
- Ali Zain (2025120)
- Ismat Fatima (2025322)

## About
We compare BFS, Uniform-Cost Search (UCS), Greedy Best-First Search and A* (with
four heuristics) on randomly generated weighted grid maps. All algorithms are
implemented from scratch with no search libraries. For every run we record nodes
expanded, path cost, optimality gap (relative to UCS) and runtime, and we test
three hypotheses about the trade-off between search effort and solution quality.

Extra experiments: weighted A*, maze maps, and an empirical check of whether each
heuristic is admissible and consistent.

## Requirements
- Python 3.11 or newer
- matplotlib (`pip install matplotlib`), needed only for the charts

## Files
Core code
- grid.py: random map generation, maze generation, neighbour function
- heuristics.py: h=0, Euclidean, Manhattan, 2xManhattan
- algorithms.py: BFS, UCS, Greedy, A*, weighted A*
- tests.py: automated correctness tests
- gui.py: Tkinter viewer (python gui.py)

Main experiments
- experiments.py: runs all algorithms, varying one factor at a time (size, density, cost range)
- plots.py: reads results.csv, prints tables and saves charts

Extra experiments
- experiments_extra.py: weighted A* sweep and maze experiment
- plots_extra.py: reads the extra results, prints tables and saves charts
- check_heuristics.py: tests admissibility and consistency of each heuristic

Results
- results.csv: main experiment results (one row per run)
- results_weighted.csv, results_maze.csv: extra experiment results
- chart_*.png: charts produced by plots.py and plots_extra.py
# Comparing Uninformed and Informed Search Algorithms for Route Planning on Weighted Grid Maps

AI-211, Section C1, GIK Institute

Team members:
- Ali Zain (2025120)
- Ismat Fatima (2025322)

## About
We compare BFS, Uniform-Cost Search (UCS), Greedy Best-First Search and A* (with
four heuristics) on randomly generated weighted grid maps. All algorithms are
implemented from scratch with no search libraries. For every run we record nodes
expanded, path cost, optimality gap (relative to UCS) and runtime, and we test
three hypotheses about the trade-off between search effort and solution quality.

Extra experiments: weighted A*, maze maps, and an empirical check of whether each
heuristic is admissible and consistent.

## Requirements
- Python 3.11 or newer
- matplotlib (`pip install matplotlib`), needed only for the charts

## Files
Core code
- grid.py: random map generation, maze generation, neighbour function
- heuristics.py: h=0, Euclidean, Manhattan, 2xManhattan
- algorithms.py: BFS, UCS, Greedy, A*, weighted A*
- tests.py: automated correctness tests

Main experiments
- experiments.py: runs all algorithms, varying one factor at a time (size, density, cost range)
- plots.py: reads results.csv, prints tables and saves charts

Extra experiments
- experiments_extra.py: weighted A* sweep and maze experiment
- plots_extra.py: reads the extra results, prints tables and saves charts
- check_heuristics.py: tests admissibility and consistency of each heuristic

Results
- results.csv: main experiment results (one row per run)
- results_weighted.csv, results_maze.csv: extra experiment results
- chart_*.png: charts produced by plots.py and plots_extra.py

## How to run (in this order, from the project folder)
1. python tests.py                (should end with ALL TESTS PASSED)
2. python experiments.py          (creates results.csv)
3. python plots.py                (creates the charts, prints tables)
4. python experiments_extra.py    (creates results_weighted.csv and results_maze.csv)
5. python plots_extra.py          (creates the extra charts, prints tables)
6. python check_heuristics.py     (prints the admissibility / consistency table)
7. gui.py: Tkinter viewer (python gui.py)

Run each experiments file before its matching plots file. All maps use fixed
random seeds, so results are reproducible (only runtimes vary by machine).
