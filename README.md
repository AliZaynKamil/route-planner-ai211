# Comparing Uninformed and Informed Search Algorithms for Route Planning on Weighted Grid Maps

AI-211, Section [C1], GIK Institute

Team members:
- Ali Zain (2025120)
- Ismat Fatima (2025322)

## About
We compare BFS, Uniform-Cost Search, Greedy Best-First Search and A* (with four
heuristics) on randomly generated weighted grid maps. All algorithms are
implemented from scratch. We measure nodes expanded, path cost, optimality gap
and runtime, and test three hypotheses about search effort versus solution quality.

## Requirements
- Python 3.11 or newer
- matplotlib (`pip install matplotlib`), only needed for the charts

## Core Files
- grid.py: random map and maze generation
- heuristics.py: h=0, Euclidean, Manhattan, 2xManhattan
- algorithms.py: BFS, UCS, Greedy, A*, weighted A*
- tests.py: automated correctness tests
-
##Main experiments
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

