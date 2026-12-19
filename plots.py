# plots.py - run with:  python plots.py   (after experiments.py)
# Reads results.csv, prints an average table and saves PNG charts.
import csv
import matplotlib
matplotlib.use("Agg")                    # draw to files, no window needed
import matplotlib.pyplot as plt

# read the csv and group the numbers: data[(factor, algorithm, value)] = [list of results]
data = {}
with open("results.csv") as f:
    for row in csv.DictReader(f):
        key = (row["factor"], row["algorithm"], float(row["value"]))
        data.setdefault(key, []).append(
            (int(row["expanded"]), float(row["gap_pct"]), float(row["runtime_ms"])))


def average(key, index):
    values = [item[index] for item in data[key]]
    return sum(values) / len(values)


factors = ["size", "density", "max_cost"]
labels = {"size": "Grid size (n x n)", "density": "Obstacle density", "max_cost": "Max cell cost"}
algorithms = []
for (factor, algo, value) in data:
    if algo not in algorithms:
        algorithms.append(algo)


def make_chart(metric_index, title, ylabel, filename_part, skip=()):
    for factor in factors:
        values = sorted({v for (fa, al, v) in data if fa == factor})
        plt.figure(figsize=(7, 4.5))
        for algo in algorithms:
            if algo in skip:
                continue
            ys = [average((factor, algo, v), metric_index) for v in values]
            plt.plot(values, ys, marker="o", label=algo)
        plt.xlabel(labels[factor])
        plt.ylabel(ylabel)
        plt.title(title + " vs " + labels[factor])
        plt.legend(fontsize=8)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(filename_part + "_" + factor + ".png", dpi=150)
        plt.close()


make_chart(0, "Nodes expanded", "Average nodes expanded", "chart_expanded")
make_chart(1, "Optimality gap", "Average gap vs optimal (%)", "chart_gap", skip=("UCS", "A*-h0"))
make_chart(2, "Runtime", "Average runtime (ms)", "chart_runtime")

# print a simple table for the report (baseline setting of each factor)
for factor in factors:
    print("\n=== Averages for", factor, "===")
    values = sorted({v for (fa, al, v) in data if fa == factor})
    for v in values:
        print("\n" + factor, "=", v)
        print("%-18s %10s %10s %12s" % ("algorithm", "expanded", "gap %", "runtime ms"))
        for algo in algorithms:
            key = (factor, algo, v)
            print("%-18s %10.1f %10.2f %12.3f" % (algo, average(key, 0), average(key, 1), average(key, 2)))
print("\nCharts saved as chart_*.png")
