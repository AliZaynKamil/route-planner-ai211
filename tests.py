# tests.py - run with:  python tests.py
from grid import generate_grid, get_neighbors
from algorithms import bfs, ucs, astar, greedy, path_cost
from heuristics import zero, euclidean, manhattan, manhattan_x2

NUM_MAPS = 300


def test_astar_matches_ucs():
    # A* with an admissible heuristic must give the same cost as UCS
    for seed in range(NUM_MAPS):
        grid, start, goal = generate_grid(20, 20, 0.25, 9, seed)
        best = ucs(grid, start, goal)[1]
        for h in (zero,  euclidean, manhattan):
            assert astar(grid, start, goal, h)[1] == best, "mismatch on seed " + str(seed)
    print("PASS: A* (h=0, Euclidean, Manhattan) cost == UCS cost")


def test_bfs_matches_ucs_on_equal_costs():
    # when every cell costs 1, BFS is optimal too
    for seed in range(NUM_MAPS):
        grid, start, goal = generate_grid(20, 20, 0.25, 1, seed)
        assert bfs(grid, start, goal)[1] == ucs(grid, start, goal)[1]
    print("PASS: BFS cost == UCS cost when all costs are 1")


def test_paths_are_valid():
    for seed in range(NUM_MAPS):
        grid, start, goal = generate_grid(15, 15, 0.2, 5, seed)
        for algo in (bfs, ucs, greedy, astar):
            path, cost, expanded, order = algo(grid, start, goal)
            if path is None:
                continue
            assert path[0] == start and path[-1] == goal
            for i in range(len(path) - 1):
                neighbors = [n for n, s in get_neighbors(grid, path[i])]
                assert path[i + 1] in neighbors
            assert cost == path_cost(grid, path)
    print("PASS: all paths are valid and costs are correct")


def test_nobody_beats_optimal():
    for seed in range(NUM_MAPS):
        grid, start, goal = generate_grid(20, 20, 0.25, 9, seed)
        best = ucs(grid, start, goal)[1]
        for result in (greedy(grid, start, goal), bfs(grid, start, goal),
                       astar(grid, start, goal, manhattan_x2)):
            if best is None:
                assert result[1] is None
            else:
                assert result[1] >= best
    print("PASS: no algorithm beats the optimal cost")


if __name__ == "__main__":
    test_astar_matches_ucs()
    test_bfs_matches_ucs_on_equal_costs()
    test_paths_are_valid()
    test_nobody_beats_optimal()
    print("ALL TESTS PASSED")
