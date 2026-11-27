"""Figures for the README."""
from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BLUE, ORANGE = "#2a78d6", "#eb6834"
INK, INK2, GRID, SURFACE = "#0b0b0b", "#52514e", "#e4e3df", "#fcfcfb"


def _style(ax):
    ax.set_facecolor(SURFACE)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color(INK2)
    ax.tick_params(colors=INK2, labelsize=9)
    ax.grid(axis="y", color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def per_user_bars(df, pipeline, path, threshold=0.70):
    """Sorted cross-subject accuracy per user; lowest 20% highlighted."""
    a = df[(df.protocol == "cross") & (df.pipeline == pipeline)].sort_values("bal_acc")
    vals = a["bal_acc"].to_numpy() * 100
    k = max(1, int(round(0.2 * len(vals))))
    colors = [ORANGE] * k + [BLUE] * (len(vals) - k)

    fig, ax = plt.subplots(figsize=(10, 4), facecolor=SURFACE)
    _style(ax)
    ax.bar(np.arange(len(vals)), vals, width=0.8, color=colors, edgecolor=SURFACE, linewidth=1)
    ax.hlines(threshold * 100, -0.5, len(vals) - 0.5, color=INK2, linewidth=1, linestyle="--")
    ax.hlines(vals.mean(), -0.5, len(vals) - 0.5, color=INK, linewidth=1)
    # if the two lines are close, push one label up and the other down so they don't overlap
    gap = 2.5 if abs(vals.mean() - threshold * 100) < 3 else 0
    up = 1 if threshold * 100 >= vals.mean() else -1
    ax.text(len(vals) - 0.3, threshold * 100 + up * gap, f"{int(threshold*100)}% usability",
            ha="left", va="center", fontsize=8, color=INK2)
    ax.text(len(vals) - 0.3, vals.mean() - up * gap, f"mean {vals.mean():.1f}%",
            ha="left", va="center", fontsize=8, color=INK)
    ax.set_xticks([])
    ax.set_xlim(-0.7, len(vals) - 0.4 + 0.12 * len(vals) + 1)
    ax.set_xlabel(f"Users, sorted by accuracy (n = {len(vals)})", color=INK2, fontsize=9)
    ax.set_ylabel("Balanced accuracy (%)", color=INK2, fontsize=9)
    ax.set_ylim(30, 105)
    ax.set_title(f"New-user accuracy, {pipeline} (leave-one-subject-out)",
                 loc="left", color=INK, fontsize=11, pad=22)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=ORANGE, label=f"Lowest 20% of users (mean {vals[:k].mean():.1f}%)"),
                       Patch(color=BLUE, label="Other users")],
              frameon=False, fontsize=8, loc="lower left", bbox_to_anchor=(0, 1.0), ncol=2)
    fig.tight_layout()
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)


def within_vs_cross(short_df, pipeline, path):
    """Own-EEG (within) vs new-user (cross) accuracy per user."""
    w = short_df["within"].to_numpy() * 100
    c = short_df["cross"].to_numpy() * 100
    fig, ax = plt.subplots(figsize=(5.5, 5.5), facecolor=SURFACE)
    _style(ax)
    ax.grid(axis="x", color=GRID, linewidth=0.8)
    ax.plot([30, 100], [30, 100], color=INK2, linewidth=1, linestyle="--")
    ax.text(97, 93, "same accuracy", rotation=45, fontsize=8, color=INK2, ha="right")
    ax.scatter(w, c, s=36, color=BLUE, edgecolor=SURFACE, linewidth=1.5, zorder=3)
    ax.set_xlim(30, 100); ax.set_ylim(30, 100)
    ax.set_xlabel("Within-subject accuracy (%) - own EEG, calibrated", color=INK2, fontsize=9)
    ax.set_ylabel("Cross-subject accuracy (%) - new user, no calibration", color=INK2, fontsize=9)
    ax.set_title(f"Who loses most as a new user? ({pipeline})", loc="left", color=INK, fontsize=11)
    fig.tight_layout()
    fig.savefig(path, dpi=150, facecolor=SURFACE)
    plt.close(fig)
