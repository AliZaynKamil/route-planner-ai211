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

## Files
- grid.py: random map and maze generation
- heuristics.py: h=0, Euclidean, Manhattan, 2xManhattan
- algorithms.py: BFS, UCS, Greedy, A*, weighted A*
- tests.py: automated correctness tests
