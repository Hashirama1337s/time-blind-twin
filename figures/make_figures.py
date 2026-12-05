"""make_figures.py -- draw the release figures from data shipped in this repository (no hand-typed numbers).

Run from anywhere:  python figures/make_figures.py
Writes figures/stray_count.svg and figures/time_blind.svg. Python 3.11, matplotlib 3.11, numpy.
"""
import json
import logging
import math
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

logging.getLogger("matplotlib.font_manager").setLevel(logging.ERROR)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CODE = os.path.join(ROOT, "code")

BG, BORDER, GRID, AX, TXT = "#1c2026", "#2f353d", "#22272e", "#9aa4ae", "#e8edf2"
ACCENT = "#39ff14"
CAT = ["#3987e5", "#d95926", "#199e70", "#c98500"]
plt.rcParams.update({"svg.fonttype": "none", "font.family": ["Segoe UI", "Helvetica", "Arial", "sans-serif"],
                     "font.size": 11, "text.color": TXT, "axes.labelcolor": TXT, "xtick.color": AX,
                     "ytick.color": AX, "axes.edgecolor": BORDER, "figure.facecolor": BG, "axes.facecolor": BG})


def load(rel):
    with open(os.path.join(CODE, rel), encoding="utf-8") as f:
        return json.load(f)


def style(ax):
    ax.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    for s in ax.spines.values():
        s.set_color(BORDER)


def stray_counts():
    """{d: [count per run]} from the shipped count files; every run must be simple/reduced and complete."""
    out = {}
    p2 = load("theory/gap3-proof/out_c3fin_P2.json")["results"]
    for r in p2:
        assert r["done"] and r["simple_C1"] and r["simple_C2"]
        out.setdefault(3, []).extend([r["n_C1"], r["n_C2"]])
    n1 = load("theory/gap3-proof/out_c3fin_N1.json")["results"]
    for r in n1:
        assert r["done"] and r["simple_C1"] and r["simple_C2"]
        out.setdefault(4, []).extend([r["n_C1"], r["n_C2"]])
    c56 = load("theory/gap3-proof/count56/results_count56.json")["runs"]
    for r in c56:
        assert r["completed"] and r["reduced"]
        out.setdefault(r["d"], []).append(r["count"])
    return out


def fig_stray():
    data = stray_counts()
    ds = sorted(data)
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=100)
    style(ax)
    dline = list(range(2, max(ds) + 1))
    ax.plot(dline, [2 * d * (d - 1) for d in dline], color=AX, linewidth=2, linestyle="--", zorder=1,
            label="intersection number 2d(d-1) (proved)")
    ax.scatter(dline, [2 * d * (d - 1) for d in dline], s=90, facecolors="none", edgecolors=AX, linewidths=2,
               zorder=2)
    for d in ds:
        vals = sorted(set(data[d]))
        assert len(vals) == 1, (d, vals)
        ax.scatter([d], vals, s=110, color=ACCENT, zorder=3)
        ax.annotate("%d  (%d runs)" % (vals[0], len(data[d])), (d, vals[0]), textcoords="offset points",
                    xytext=(-14, 12), ha="right", color=TXT, fontsize=11)
    ax.scatter([], [], s=110, color=ACCENT, label="exact count mod p, every run agrees")
    ax.set_xlabel("size d of the larger part at a 2 x d cut")
    ax.set_ylabel("stray solutions per case")
    ax.set_xticks(dline)
    ax.set_xlim(1.6, max(ds) + 0.4)
    ax.set_ylim(0, 2 * max(ds) * (max(ds) - 1) * 1.15)
    ax.set_title("The stray count follows 2d(d-1) wherever it was computed", color=TXT, fontsize=14, loc="left")
    leg = ax.legend(loc="upper left", frameon=False)
    for t in leg.get_texts():
        t.set_color(TXT)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "stray_count.svg"), facecolor=BG)
    if os.environ.get("FIG_PNG"):
        fig.savefig(os.path.join(os.environ["FIG_PNG"], "stray_count.png"), facecolor=BG)
    plt.close(fig)
    return {d: (sorted(set(v))[0], len(v)) for d, v in data.items()}


def fig_time_blind():
    m4 = load("probe/mirror/results_mirror.json")["M4"]
    fig, ax = plt.subplots(figsize=(9, 5.2), dpi=100)
    style(ax)
    summary = {}
    systems = [k for k in m4 if isinstance(m4[k], list)]
    for i, sysname in enumerate(systems):
        rows = [r for r in m4[sysname] if isinstance(r, dict)]
        fw = [r["forward_max_diff"] for r in rows]
        sy = [r["symmetric_max_diff"] for r in rows]
        off = (i - (len(systems) - 1) / 2) * 0.12
        ax.scatter([0 + off] * len(sy), sy, s=60, color=CAT[i], alpha=0.85, label="%s worlds (%d)" % (sysname, len(rows)))
        ax.scatter([1 + off] * len(fw), fw, s=60, color=CAT[i], alpha=0.85)
        summary[sysname] = (len(rows), max(sy), min(fw))
    ax.set_yscale("log")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["time-blind data\n(symmetric in time)", "forward data\n(one direction of time)"])
    ax.set_xlim(-0.6, 1.6)
    ax.set_ylabel("largest difference between true split and twin (log scale)")
    ax.set_title("Time-blind data cannot see the twin; forward data can", color=TXT, fontsize=14, loc="left")
    smax = max(v[1] for v in summary.values())
    fmin = min(v[2] for v in summary.values())
    e = math.floor(math.log10(smax))
    s_up = math.ceil(smax / 10 ** (e - 1)) / 10.0  # rounded up: printed value is an upper bound
    f_dn = math.floor(fmin * 1000) / 1000  # rounded down: printed value is a lower bound
    ax.annotate("all <= %.1fe%d (rounding noise)" % (s_up, e), (0, smax), textcoords="offset points", xytext=(0, 14),
                ha="center", color=TXT)
    ax.annotate("all >= %.3f" % f_dn, (1, fmin), textcoords="offset points", xytext=(0, -22), ha="center",
                color=TXT)
    leg = ax.legend(loc="center left", frameon=False)
    for t in leg.get_texts():
        t.set_color(TXT)
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "time_blind.svg"), facecolor=BG)
    if os.environ.get("FIG_PNG"):
        fig.savefig(os.path.join(os.environ["FIG_PNG"], "time_blind.png"), facecolor=BG)
    plt.close(fig)
    return summary


if __name__ == "__main__":
    print("stray_count:", fig_stray())
    print("time_blind:", fig_time_blind())
