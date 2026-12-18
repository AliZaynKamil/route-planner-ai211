# heuristics.py - each function takes (cell, goal) and estimates the remaining cost
# The minimum step cost is 1, so Manhattan and Euclidean never overestimate (admissible).


def zero(cell, goal):
    return 0


def euclidean(cell, goal):
    dr = cell[0] - goal[0]
    dc = cell[1] - goal[1]
    return (dr * dr + dc * dc) ** 0.5


def manhattan(cell, goal):
    return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1])


def manhattan_x2(cell, goal):
    # deliberately inadmissible: overestimates the remaining cost
    return 2 * manhattan(cell, goal)
