# gui.py - simple Tkinter viewer for the search algorithms.   Run with:  python gui.py
# Uses only the standard library plus our own files (grid, heuristics, algorithms).
import time
import tkinter as tk
from tkinter import ttk

from grid import generate_grid, generate_maze
from heuristics import zero, euclidean, manhattan, manhattan_x2
from algorithms import bfs, ucs, greedy, astar, weighted_astar

HEURISTICS = {"h=0": zero, "Euclidean": euclidean, "Manhattan": manhattan, "2xManhattan": manhattan_x2}
ALGORITHMS = ["BFS", "UCS", "Greedy", "A*", "Weighted A*"]
CANVAS_SIZE = 600

WALL = "#222222"
START = "#2ecc71"
GOAL = "#e74c3c"
EXPLORED = "#ffd27f"
PATH = "#8e44ad"


def run_algorithm(name, grid, start, goal, h, weight):
    # returns (path, cost, expanded, order)
    if name == "BFS":
        return bfs(grid, start, goal)
    if name == "UCS":
        return ucs(grid, start, goal)
    if name == "Greedy":
        return greedy(grid, start, goal, h)
    if name == "A*":
        return astar(grid, start, goal, h)
    return weighted_astar(grid, start, goal, h, weight)


def to_number(text, default, low, high, as_int=True):
    # read a number from a text box, fall back to the default, keep it in range
    try:
        value = int(float(text)) if as_int else float(text)
    except ValueError:
        value = default
    return max(low, min(high, value))


class App:
    def __init__(self, root):
        self.root = root
        root.title("Route Planner - search algorithm viewer")
        self.grid = None
        self.start = self.goal = None
        self.cs = 20                 # cell size in pixels
        self.max_cost = 5
        self.rects = {}
        self.job = None              # id of the running animation

        # ---------- left: controls ----------
        left = tk.Frame(root, padx=8, pady=8)
        left.grid(row=0, column=0, sticky="n")
        self.size_var = tk.StringVar(value="25")
        self.density_var = tk.StringVar(value="0.2")
        self.cost_var = tk.StringVar(value="5")
        self.seed_var = tk.StringVar(value="1")
        self.weight_var = tk.StringVar(value="2")
        self.type_var = tk.StringVar(value="Random")
        self.algo_var = tk.StringVar(value="A*")
        self.heur_var = tk.StringVar(value="Manhattan")

        def row(label, widget):
            tk.Label(left, text=label, anchor="w").pack(fill="x")
            widget.pack(fill="x", pady=(0, 4))

        row("Map type", ttk.Combobox(left, textvariable=self.type_var, values=["Random", "Maze"], state="readonly"))
        row("Size (cells per side)", tk.Entry(left, textvariable=self.size_var))
        row("Obstacle density (0-0.45)", tk.Entry(left, textvariable=self.density_var))
        row("Max cell cost (1-20)", tk.Entry(left, textvariable=self.cost_var))
        row("Random seed", tk.Entry(left, textvariable=self.seed_var))
        tk.Button(left, text="New Map", command=self.new_map).pack(fill="x", pady=(0, 10))

        row("Algorithm", ttk.Combobox(left, textvariable=self.algo_var, values=ALGORITHMS, state="readonly"))
        row("Heuristic", ttk.Combobox(left, textvariable=self.heur_var, values=list(HEURISTICS), state="readonly"))
        row("Weight (Weighted A*)", tk.Entry(left, textvariable=self.weight_var))
        tk.Button(left, text="Run", command=self.run).pack(fill="x", pady=2)
        tk.Button(left, text="Clear", command=self.clear).pack(fill="x", pady=2)
        tk.Button(left, text="Compare All", command=self.compare).pack(fill="x", pady=2)

        tk.Label(left, text="\nLegend", anchor="w").pack(fill="x")
        for text, color, fg in [("start", START, "black"), ("goal", GOAL, "white"), ("explored", EXPLORED, "black"),
                                ("final path", PATH, "white"), ("wall", WALL, "white")]:
            tk.Label(left, text=text, bg=color, fg=fg).pack(fill="x", pady=1)
        tk.Label(left, text="blue shades = cell cost\n(darker = more expensive)\nClick a cell to toggle a wall",
                 justify="left").pack(fill="x", pady=6)

        # ---------- middle: canvas and stats ----------
        middle = tk.Frame(root, padx=4, pady=8)
        middle.grid(row=0, column=1)
        self.canvas = tk.Canvas(middle, width=CANVAS_SIZE, height=CANVAS_SIZE, bg="white", highlightthickness=0)
        self.canvas.pack()
        self.canvas.bind("<Button-1>", self.toggle_wall)
        self.stats = tk.StringVar(value="Press 'New Map', then 'Run'.")
        tk.Label(middle, textvariable=self.stats, justify="left", font=("Arial", 10, "bold")).pack(anchor="w", pady=6)

        # ---------- right: comparison table ----------
        right = tk.Frame(root, padx=8, pady=8)
        right.grid(row=0, column=2, sticky="n")
        tk.Label(right, text="Compare All results", font=("Arial", 10, "bold")).pack(anchor="w")
        self.table = tk.Text(right, width=50, height=22, font=("Courier", 9), state="disabled")
        self.table.pack()

        self.new_map()

    # ---------- map and drawing ----------
    def new_map(self):
        self.stop_animation()
        size = to_number(self.size_var.get(), 25, 5, 60)
        self.max_cost = to_number(self.cost_var.get(), 5, 1, 20)
        density = to_number(self.density_var.get(), 0.2, 0.0, 0.45, as_int=False)
        seed = to_number(self.seed_var.get(), 1, 0, 10**6)
        if self.type_var.get() == "Maze":
            if size % 2 == 0:
                size += 1            # mazes need an odd size
            self.grid, self.start, self.goal = generate_maze(size, self.max_cost, 0.1, seed)
        else:
            self.grid, self.start, self.goal = generate_grid(size, size, density, self.max_cost, seed)
        self.size_var.set(str(size))
        self.cs = CANVAS_SIZE // size
        self.draw_grid()
        self.stats.set("New map: %d x %d. Press 'Run'." % (size, size))

    def cell_color(self, r, c):
        if (r, c) == self.start:
            return START
        if (r, c) == self.goal:
            return GOAL
        cost = self.grid[r][c]
        if cost == 0:
            return WALL
        t = (cost - 1) / max(1, self.max_cost - 1)      # 0 = cheap, 1 = expensive
        red = int(235 - 150 * t)
        green = int(242 - 130 * t)
        return "#%02x%02x%02x" % (red, green, 255 - int(40 * t))

    def draw_grid(self):
        self.canvas.delete("all")
        self.rects = {}
        n = len(self.grid)
        for r in range(n):
            for c in range(n):
                x, y = c * self.cs, r * self.cs
                self.rects[(r, c)] = self.canvas.create_rectangle(
                    x, y, x + self.cs, y + self.cs, fill=self.cell_color(r, c), outline="#cccccc")
                if self.cs >= 22 and self.grid[r][c] > 0:     # show the cost when cells are big enough
                    self.canvas.create_text(x + self.cs / 2, y + self.cs / 2, text=str(self.grid[r][c]),
                                            font=("Arial", 8), fill="#333333")

    def recolor_all(self):
        for (r, c), rect in self.rects.items():
            self.canvas.itemconfig(rect, fill=self.cell_color(r, c))

    def toggle_wall(self, event):
        c, r = event.x // self.cs, event.y // self.cs
        if (r, c) in self.rects and (r, c) not in (self.start, self.goal):
            self.grid[r][c] = 0 if self.grid[r][c] > 0 else 1
            self.stop_animation()
            self.recolor_all()
            self.canvas.itemconfig(self.rects[(r, c)], fill=self.cell_color(r, c))

    def clear(self):
        self.stop_animation()
        self.recolor_all()
        self.stats.set("Cleared.")

    def stop_animation(self):
        if self.job is not None:
            self.root.after_cancel(self.job)
            self.job = None

    # ---------- running one algorithm ----------
    def run(self):
        self.stop_animation()
        self.recolor_all()
        name = self.algo_var.get()
        h = HEURISTICS[self.heur_var.get()]
        weight = to_number(self.weight_var.get(), 2, 1, 20, as_int=False)
        t0 = time.perf_counter()
        path, cost, expanded, order = run_algorithm(name, self.grid, self.start, self.goal, h, weight)
        ms = (time.perf_counter() - t0) * 1000
        if path is None:
            self.stats.set("%s: no path found. Nodes expanded: %d" % (name, expanded))
            self.animate(order, None)
            return
        best = ucs(self.grid, self.start, self.goal)[1]
        gap = 100.0 * (cost - best) / best
        extra = " (%s)" % self.heur_var.get() if name in ("Greedy", "A*", "Weighted A*") else ""
        self.stats.set("%s%s: cost = %d | nodes expanded = %d | path length = %d steps\n"
                       "optimality gap vs UCS = %.1f%% | time = %.2f ms"
                       % (name, extra, cost, expanded, len(path) - 1, gap, ms))
        self.animate(order, path)

    def animate(self, order, path):
        batch = max(1, len(order) // 80)        # show about 80 frames
        state = {"i": 0}

        def step():
            for cell in order[state["i"]:state["i"] + batch]:
                if cell not in (self.start, self.goal):
                    self.canvas.itemconfig(self.rects[cell], fill=EXPLORED)
            state["i"] += batch
            if state["i"] < len(order):
                self.job = self.root.after(15, step)
            else:
                self.job = None
                if path:
                    for cell in path[1:-1]:
                        self.canvas.itemconfig(self.rects[cell], fill=PATH)

        step()

    # ---------- run everything on the same map ----------
    def compare(self):
        weight = to_number(self.weight_var.get(), 2, 1, 20, as_int=False)
        variants = [("BFS", "BFS", zero), ("UCS", "UCS", zero), ("Greedy-Manhattan", "Greedy", manhattan),
                    ("A*-h0", "A*", zero), ("A*-Euclidean", "A*", euclidean), ("A*-Manhattan", "A*", manhattan),
                    ("A*-2xManhattan", "A*", manhattan_x2), ("W-A* (w=%g)" % weight, "Weighted A*", manhattan)]
        best = ucs(self.grid, self.start, self.goal)[1]
        lines = ["%-18s %5s %8s %6s %7s" % ("algorithm", "cost", "expanded", "gap %", "ms")]
        for label, name, h in variants:
            t0 = time.perf_counter()
            path, cost, expanded, order = run_algorithm(name, self.grid, self.start, self.goal, h, weight)
            ms = (time.perf_counter() - t0) * 1000
            if path is None:
                lines.append("%-18s %5s %8d %6s %7.2f" % (label, "-", expanded, "-", ms))
            else:
                lines.append("%-18s %5d %8d %6.1f %7.2f" % (label, cost, expanded, 100.0 * (cost - best) / best, ms))
        self.table.config(state="normal")
        self.table.delete("1.0", "end")
        self.table.insert("end", "\n".join(lines))
        self.table.config(state="disabled")
        self.stats.set("Compared all algorithms on the current map (see the table on the right).")


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
