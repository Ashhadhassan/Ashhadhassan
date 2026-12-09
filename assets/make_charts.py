"""Draw the profile README charts (light and dark SVGs).

Numbers come from the project READMEs:
  Nokri         docs/benchmark_results.md (human-labelled test split, 222 queries)
  Pantry-Solver README "Evaluation" (992 Food.com user sessions)
Run: python make_charts.py
"""
import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = pathlib.Path(__file__).resolve().parent
plt.rcParams.update({"svg.fonttype": "path", "font.family": "DejaVu Sans", "font.size": 10})

THEMES = {
    "light": dict(text="#191919", muted="#666666", grid="#e5e5e5", accent="#257de0", other="#a3a3a3"),
    "dark": dict(text="#e6edf3", muted="#9198a1", grid="#30363d", accent="#338ced", other="#6e7681"),
}


def frame(ax, t):
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.spines["bottom"].set_color(t["grid"])
    ax.tick_params(colors=t["muted"], length=0)
    ax.xaxis.grid(True, color=t["grid"], linewidth=0.8)
    ax.set_axisbelow(True)
    ax.set_facecolor("none")


def hbars(ax, labels, values, highlight, t, fmt, xmax):
    """Thin horizontal bars from one baseline, value label at the end of each."""
    h = 0.42
    for i, (lab, v) in enumerate(zip(labels, values)):
        y = len(labels) - 1 - i
        c = t["accent"] if i == highlight else t["other"]
        ax.add_patch(FancyBboxPatch((0, y - h / 2), max(v, xmax * 0.004), h,
                                    boxstyle=f"round,pad=0,rounding_size={h * 0.18}",
                                    mutation_aspect=1 / (xmax / len(labels)) * 2.2,
                                    linewidth=0, facecolor=c))
        ax.text(v + xmax * 0.015, y, fmt(v), va="center", fontsize=9.5,
                color=t["text"], fontweight="bold" if i == highlight else "normal")
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(list(reversed(labels)), color=t["text"])
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, len(labels) - 0.4)


def title(fig, text, sub, t):
    fig.text(0.02, 0.95, text, fontsize=12.5, fontweight="bold", color=t["text"], va="top")
    fig.text(0.02, 0.86, sub, fontsize=9.5, color=t["muted"], va="top")


def nokri_quality(t):
    engines = ["TF-IDF (shipped)", "MiniLM + FAISS", "LightGBM LambdaRank", "Random order"]
    mean = [0.721, 0.698, 0.696, 0.662]
    lo = [0.693, 0.666, 0.663, 0.630]
    hi = [0.750, 0.728, 0.729, 0.692]
    fig, ax = plt.subplots(figsize=(6.4, 2.9))
    fig.subplots_adjust(left=0.30, right=0.97, top=0.74, bottom=0.17)
    title(fig, "Nokri: ranking quality", "NDCG@5 on 222 human-labelled resumes, with 95% bootstrap CIs", t)
    for i, (m, a, b) in enumerate(zip(mean, lo, hi)):
        y = len(engines) - 1 - i
        c = t["accent"] if i == 0 else t["other"]
        ax.plot([a, b], [y, y], color=c, linewidth=2, solid_capstyle="round")
        ax.plot([m], [y], "o", markersize=8, color=c, markeredgecolor="none")
        ax.text(b + 0.004, y, f"{m:.3f}", va="center", fontsize=9.5, color=t["text"],
                fontweight="bold" if i == 0 else "normal")
    ax.set_yticks(range(len(engines)))
    ax.set_yticklabels(list(reversed(engines)), color=t["text"])
    ax.set_xlim(0.62, 0.77)
    ax.set_ylim(-0.6, len(engines) - 0.4)
    frame(ax, t)
    return fig


def nokri_latency(t):
    fig, ax = plt.subplots(figsize=(6.4, 2.4))
    fig.subplots_adjust(left=0.30, right=0.97, top=0.70, bottom=0.17)
    title(fig, "Nokri: latency", "p95 rank_jobs time on one CPU, 337-job index (ms)", t)
    hbars(ax, ["TF-IDF (shipped)", "MiniLM + FAISS", "LightGBM LambdaRank"], [4, 92, 196], 0, t,
          lambda v: f"{v:.0f} ms", 230)
    frame(ax, t)
    return fig


def pantry(t):
    algos = ["IDF solver (ours)", "TF-IDF cosine", "Unweighted Jaccard", "Popularity"]
    missing = [0.89, 1.93, 2.96, 7.08]
    hit10 = [70.6, 84.3, 62.6, 0.9]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.6, 2.9), sharey=True)
    fig.subplots_adjust(left=0.22, right=0.97, top=0.70, bottom=0.17, wspace=0.12)
    title(fig, "Pantry-Solver: evaluation on 992 real sessions",
          "Left: ingredients you'd still need to buy (lower is better). Right: held-out recipe found in top 10.", t)
    hbars(a1, algos, missing, 0, t, lambda v: f"{v:.2f}", 8.6)
    hbars(a2, algos, hit10, 0, t, lambda v: f"{v:.1f}%", 100)
    a1.set_title("Missing items in top 5", fontsize=9.5, color=t["muted"], loc="left")
    a2.set_title("Hit@10", fontsize=9.5, color=t["muted"], loc="left")
    for a in (a1, a2):
        frame(a, t)
    a2.tick_params(labelleft=False)
    return fig


def main():
    for name, fn in [("nokri-quality", nokri_quality), ("nokri-latency", nokri_latency), ("pantry-eval", pantry)]:
        for mode, t in THEMES.items():
            fig = fn(t)
            fig.savefig(OUT / f"{name}-{mode}.svg", transparent=True)
            plt.close(fig)
            print("wrote", f"{name}-{mode}.svg")


if __name__ == "__main__":
    main()
