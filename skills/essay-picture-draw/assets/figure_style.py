"""Shared Matplotlib settings at final manuscript size."""
from pathlib import Path

import matplotlib.pyplot as plt

PALETTE = {
    "input": ("#D62728", "#FFF1F1"),
    "graph": ("#0077C8", "#EDF6FF"),
    "feature": ("#00823B", "#F0FAF2"),
    "network": ("#7B1FA2", "#F7F0FC"),
    "output": ("#008C7A", "#EEFAF7"),
    "optimization": ("#E66A00", "#FFF8E8"),
}
WIDTH_MM = {"single": 88, "double": 180}
LINES = {"frame": 1.2, "arrow": 1.4, "curve": 1.7, "edge": 0.7, "grid": 0.5}
PANEL_LABEL_PT = 11
NODE_SIZE_PT = 7
PANEL_GAP = 0.35


def configure(font="DejaVu Sans"):
    plt.rcParams.update({
        "font.family": font, "font.size": 9, "axes.titlesize": 12,
        "axes.titleweight": "bold", "axes.labelsize": 9, "legend.fontsize": 8,
        "xtick.labelsize": 8, "ytick.labelsize": 8, "text.color": "#24282B",
        "grid.linewidth": LINES["grid"], "grid.color": "#DCE2E6",
        "lines.linewidth": LINES["curve"], "figure.facecolor": "white",
        "pdf.fonttype": 42, "pdf.use14corefonts": False, "svg.fonttype": "none",
    })


def size_mm(width, height):
    return width / 25.4, height / 25.4


def export(fig, directory, stem, dpi=400):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    for extension in ("png", "pdf", "svg"):
        fig.savefig(directory / f"{stem}.{extension}", dpi=dpi, facecolor="white")
