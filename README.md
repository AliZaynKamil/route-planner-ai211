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
heuristic is admissible and consistent. A small Tkinter GUI lets you watch the
algorithms run on a single map.

## Requirements
- Python 3.11 or newer
- matplotlib (`pip install matplotlib`), needed only for the charts
- Tkinter (included with Python), needed only for gui.py

## Files

**Core code**
- grid.py: random map generation, maze generation, neighbour function
- heuristics.py: h=0, Euclidean, Manhattan, 2xManhattan
- algorithms.py: BFS, UCS, Greedy, A*, weighted A*
- tests.py: automated correctness tests
- gui.py: Tkinter viewer for running the algorithms on one map

**Main experiments**
- experiments.py: runs all algorithms, varying one factor at a time (size, density, cost range)
- plots.py: reads results.csv, prints tables and saves charts

**Extra experiments**
- experiments_extra.py: weighted A* sweep and maze experiment
- plots_extra.py: reads the extra results, prints tables and saves charts
- check_heuristics.py: tests admissibility and consistency of each heuristic

**Results and report**
- results.csv: main experiment results (one row per run)
- results_weighted.csv, results_maze.csv: extra experiment results
- chart_*.png: charts produced by plots.py and plots_extra.py
- Route_Planner_Report_2025120_2025322.pdf: the project report

## How to run (in this order, from the project folder)
1. python tests.py (should end with ALL TESTS PASSED)
2. python experiments.py (creates results.csv)
3. python plots.py (creates the charts, prints tables)
4. python experiments_extra.py (creates results_weighted.csv and results_maze.csv)
5. python plots_extra.py (creates the extra charts, prints tables)
6. python check_heuristics.py (prints the admissibility / consistency table)
7. python gui.py (opens the viewer)

Run each experiments file before its matching plots file. All maps use fixed
random seeds, so results are reproducible (only runtimes vary by machine).

## GUI demo
To see the first baseline map of the experiments, run `python gui.py` and enter
size 30, density 0.2, max cost 5, seed 0, then click New Map and Run.
Expected: UCS cost 121 (708 nodes), A* Manhattan cost 121 (664 nodes),
Greedy Manhattan cost 186 (67 nodes).
