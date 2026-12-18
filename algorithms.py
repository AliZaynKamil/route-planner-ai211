# algorithms.py - BFS, UCS, Greedy Best-First, A*
# Every algorithm returns:  (path, cost, expanded, order)
#   path     = list of cells from start to goal (None if no path exists)
#   cost     = total cost of the path (None if no path exists)
#   expanded = number of nodes expanded (counted when a node is popped)
#   order    = the cells in the order they were expanded (used by the GUI)
import heapq
from collections import deque
from grid import get_neighbors
from heuristics import manhattan


def build_path(parent, goal):
    # walk backwards from the goal using the parent links
    path = []
    node = goal
    while node is not None:
        path.append(node)
        node = parent[node]
    path.reverse()
    return path


def path_cost(grid, path):
    # cost = sum of the costs of every cell entered (start cell is free)
    total = 0
    for (r, c) in path[1:]:
        total += grid[r][c]
    return total


def bfs(grid, start, goal, heuristic=None):
    # ignores costs: finds the path with the fewest steps
    queue = deque([start])
    parent = {start: None}
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        if node == goal:
            path = build_path(parent, goal)
            return path, path_cost(grid, path), len(order), order
        for nxt, step in get_neighbors(grid, node):
            if nxt not in parent:
                parent[nxt] = node
                queue.append(nxt)
    return None, None, len(order), order


def best_first(grid, start, goal, heuristic, use_g, use_h, weight=1):
    # One function for UCS, Greedy and A*. They differ only in the priority:
    #   UCS    : f = g
    #   Greedy : f = h
    #   A*     : f = g + h
    #   Weighted A* : f = g + weight * h   (weight = 1 is normal A*)
    g = {start: 0}               # best known cost to reach each cell
    parent = {start: None}
    counter = 0                  # tie-breaker: first in, first out
    heap = [(0, counter, start)]
    closed = set()               # cells already expanded
    order = []

    while heap:
        f, _, node = heapq.heappop(heap)
        if node in closed:
            continue             # old duplicate entry, skip it
        closed.add(node)
        order.append(node)

        if node == goal:
            path = build_path(parent, goal)
            return path, g[goal], len(order), order

        for nxt, step in get_neighbors(grid, node):
            new_g = g[node] + step
            if nxt not in g or new_g < g[nxt]:
                g[nxt] = new_g
                parent[nxt] = node
                closed.discard(nxt)      # re-open: needed if heuristic is inconsistent
                priority = 0
                if use_g:
                    priority += new_g
                if use_h:
                    priority += weight * heuristic(nxt, goal)
                counter += 1
                heapq.heappush(heap, (priority, counter, nxt))
    return None, None, len(order), order


def ucs(grid, start, goal, heuristic=None):
    return best_first(grid, start, goal, None, True, False)


def astar(grid, start, goal, heuristic=manhattan):
    return best_first(grid, start, goal, heuristic, True, True)


def weighted_astar(grid, start, goal, heuristic=manhattan, weight=1):
    # With an admissible h, the cost is guaranteed to be at most weight * optimal cost
    return best_first(grid, start, goal, heuristic, True, True, weight)


def greedy(grid, start, goal, heuristic=manhattan):
    # Greedy only looks at h and never revisits a cell, so it is fast but not optimal
    parent = {start: None}
    counter = 0
    heap = [(heuristic(start, goal), counter, start)]
    visited = set()
    order = []
    while heap:
        h, _, node = heapq.heappop(heap)
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        if node == goal:
            path = build_path(parent, goal)
            return path, path_cost(grid, path), len(order), order
        for nxt, step in get_neighbors(grid, node):
            if nxt not in visited and nxt not in parent:
                parent[nxt] = node
                counter += 1
                heapq.heappush(heap, (heuristic(nxt, goal), counter, nxt))
    return None, None, len(order), order
