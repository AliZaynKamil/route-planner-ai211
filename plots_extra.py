# plots_extra.py - run with:  python plots_extra.py  (after experiments_extra.py)
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load(filename):
    with open(filename) as f:
        return list(csv.DictReader(f))


def mean(values):
    return sum(values) / len(values)


# ---------- weighted A* ----------
rows = load("results_weighted.csv")
weights = sorted({float(r["weight"]) for r in rows})
print("=== Weighted A* (Manhattan, 40x40, 20% walls) ===")
print("%-9s %-7s %10s %10s %10s %12s" % ("max_cost", "weight", "expanded", "avg gap %", "max gap %", "within bound"))
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))
for max_cost in sorted({int(r["max_cost"]) for r in rows}):
    exp_line, gap_line = [], []
    for w in weights:
        subset = [r for r in rows if int(r["max_cost"]) == max_cost and float(r["weight"]) == w]
        exp = mean([int(r["expanded"]) for r in subset])
        gaps = [float(r["gap_pct"]) for r in subset]
        ok = sum(1 for r in subset if r["within_bound"] == "True")
        exp_line.append(exp)
        gap_line.append(mean(gaps))
        print("%-9d %-7s %10.1f %10.2f %10.2f %9d/%d" % (max_cost, w, exp, mean(gaps), max(gaps), ok, len(subset)))
    axes[0].plot(weights, exp_line, marker="o", label="costs 1 to " + str(max_cost))
    axes[1].plot(weights, gap_line, marker="o", label="costs 1 to " + str(max_cost))
axes[0].set_xlabel("Weight w"); axes[0].set_ylabel("Average nodes expanded")
axes[0].set_title("Search effort vs weight")
axes[1].set_xlabel("Weight w"); axes[1].set_ylabel("Average optimality gap (%)")
axes[1].set_title("Solution quality vs weight")
for ax in axes:
    ax.legend(); ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig("chart_weighted.png", dpi=150)
plt.close()

# ---------- maze ----------
rows = load("results_maze.csv")
algorithms = []
for r in rows:
    if r["algorithm"] not in algorithms:
        algorithms.append(r["algorithm"])
sizes = sorted({int(r["size"]) for r in rows})

print("\n=== Maze maps (10% extra openings, costs 1 to 5) ===")
for size in sizes:
    print("\nmaze size", size)
    print("%-18s %10s %10s %12s" % ("algorithm", "expanded", "gap %", "runtime ms"))
    for algo in algorithms:
        subset = [r for r in rows if int(r["size"]) == size and r["algorithm"] == algo]
        print("%-18s %10.1f %10.2f %12.3f" % (algo, mean([int(r["expanded"]) for r in subset]),
              mean([float(r["gap_pct"]) for r in subset]), mean([float(r["runtime_ms"]) for r in subset])))

for metric, ylabel, filename in [("expanded", "Average nodes expanded", "chart_maze_expanded.png"),
                                 ("gap_pct", "Average optimality gap (%)", "chart_maze_gap.png")]:
    plt.figure(figsize=(7, 4.5))
    for algo in algorithms:
        if metric == "gap_pct" and algo in ("UCS", "A*-h0"):
            continue
        ys = []
        for size in sizes:
            subset = [r for r in rows if int(r["size"]) == size and r["algorithm"] == algo]
            ys.append(mean([float(r[metric]) for r in subset]))
        plt.plot(sizes, ys, marker="o", label=algo)
    plt.xlabel("Maze size (n x n)"); plt.ylabel(ylabel)
    plt.title(ylabel + " on mazes")
    plt.legend(fontsize=8); plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()
print("\nCharts saved: chart_weighted.png, chart_maze_expanded.png, chart_maze_gap.png")
