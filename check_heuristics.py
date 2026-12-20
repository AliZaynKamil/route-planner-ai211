# check_heuristics.py - run with:  python check_heuristics.py
# Tests (not just claims) whether each heuristic is admissible and consistent.
#   admissible : h(cell) <= true cost from that cell to the goal, for every cell
#   consistent : h(a) <= cost(a -> b) + h(b), for every move a -> b
# The true cost to the goal is found by running Dijkstra backwards from the goal.
import heapq
from grid import generate_grid, get_neighbors
from heuristics import zero, euclidean, manhattan, manhattan_x2

HEURISTICS = [("h=0", zero), ("Euclidean", euclidean),
              ("Manhattan", manhattan), ("2xManhattan", manhattan_x2)]
NUM_MAPS = 200
EPS = 1e-9                                   # tolerance for decimal rounding


def true_costs_to_goal(grid, goal):
    # moving into cell v costs grid[v], so going backwards from v to a neighbour u
    # (the move u -> v) adds grid[v]
    dist = {goal: 0}
    heap = [(0, goal)]
    while heap:
        d, v = heapq.heappop(heap)
        if d > dist[v]:
            continue
        r, c = v
        for u, _ in get_neighbors(grid, v):      # neighbours are symmetric
            new_d = d + grid[r][c]
            if u not in dist or new_d < dist[u]:
                dist[u] = new_d
                heapq.heappush(heap, (new_d, u))
    return dist


def check(max_cost):
    print("\n--- cost range 1 to", max_cost, "(" + str(NUM_MAPS), "maps, 30x30, 20% walls) ---")
    print("%-14s %-24s %-24s %s" % ("heuristic", "admissible violations", "consistent violations", "worst h / true cost"))
    for name, h in HEURISTICS:
        adm_bad = adm_total = con_bad = con_total = 0
        worst = 0.0
        for seed in range(NUM_MAPS):
            grid, start, goal = generate_grid(30, 30, 0.2, max_cost, seed)
            dist = true_costs_to_goal(grid, goal)
            for cell in dist:
                if cell == goal:
                    continue
                adm_total += 1
                if h(cell, goal) > dist[cell] + EPS:
                    adm_bad += 1
                if h(cell, goal) / dist[cell] > worst:
                    worst = h(cell, goal) / dist[cell]
                for nxt, step in get_neighbors(grid, cell):
                    con_total += 1
                    if h(cell, goal) > step + h(nxt, goal) + EPS:
                        con_bad += 1
        print("%-14s %-24s %-24s %.2f" % (
            name,
            "%d / %d (%.1f%%)" % (adm_bad, adm_total, 100.0 * adm_bad / adm_total),
            "%d / %d (%.1f%%)" % (con_bad, con_total, 100.0 * con_bad / con_total),
            worst))


if __name__ == "__main__":
    for mc in (1, 5, 10):
        check(mc)
    print("\nA heuristic is admissible when its violations are 0 (worst ratio <= 1).")
