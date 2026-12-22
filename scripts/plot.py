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

plt.close(fig)

with open("results/tracking_150.csv") as stream:
    models = list(csv.DictReader(stream))
fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained", sharey=True)
colors = {"2D": "#19766d", "3D": "#49559b"}
for ax, metric, title in zip(axes, ["epe_vis_cm", "acc10_pct"],
                             ["Visible EPE (cm) | lower is better", "Accuracy at 10 mm (%) | higher is better"]):
    values = [float(row[metric]) for row in models]
    bars = ax.barh([row["model"] for row in models], values,
                   color=[colors[row["type"]] for row in models], height=.62)
    ax.bar_label(bars, padding=4, fmt="%.2f")
    ax.set(xlim=(0, max(values)*1.22), title=title)
    ax.spines[["right", "top"]].set_visible(False)
axes[0].invert_yaxis()
fig.suptitle("150 frames   /   2D trackers in teal, 3D trackers in blue", fontsize=14)
fig.savefig("results/tracking_150.png", dpi=170)
plt.close(fig)
