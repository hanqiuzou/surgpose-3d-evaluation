import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

with open("results/benchmark.csv") as stream:
    rows = list(csv.DictReader(stream))
fig, axes = plt.subplots(1, 2, figsize=(8, 2.6), layout="constrained")
for ax, key, label in zip(axes, ["epe_mm", "failure_pct"], ["EPE (mm)", "Failure (%)"]):
    bars = ax.barh([r["model"] for r in rows], [float(r[key]) for r in rows],
                   color=["#267987", "#455780"], height=.55)
    ax.bar_label(bars, padding=3)
    ax.set(xlabel=label, xlim=(0, 1.25*max(b.get_width() for b in bars)))
fig.savefig("results/benchmark.png", dpi=160)
