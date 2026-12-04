"""Reproduce the Hawk campaign's original two-Tofino scatter plot from recorded epochs."""

import argparse

import matplotlib.pyplot as plt
import numpy as np

from analyze_results import fault_vlink, read_measurements, recovered_on_link


def read_points():
    points = {0: [], 1: []}
    for _, run in read_measurements():
        vlink = fault_vlink(run)
        physical_link = 0 if vlink < 2 else 1
        for epoch in run["epochs"]:
            injected = epoch["injector_delta"]
            if epoch["faulty"] and injected > 0:
                points[physical_link].append((injected, recovered_on_link(epoch, vlink)))
    return points


def render(output):
    points = read_points()
    plt.rcParams.update({
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Nimbus Roman", "Liberation Serif",
                       "TeX Gyre Termes", "DejaVu Serif"],
        "mathtext.fontset": "stix", "font.size": 8.0,
        "axes.linewidth": 0.6, "xtick.direction": "out", "ytick.direction": "out",
        "xtick.major.size": 2.0, "ytick.major.size": 2.0,
        "xtick.major.width": 0.5, "ytick.major.width": 0.5,
        "xtick.minor.size": 1.0, "ytick.minor.size": 1.0,
        "legend.handlelength": 1.5, "legend.labelspacing": 0.22,
        "legend.borderaxespad": 0.3, "legend.columnspacing": 0.8,
        "savefig.bbox": None, "savefig.pad_inches": 0,
    })
    fig, ax = plt.subplots(figsize=(3.33, 1.95))
    upper = 1.7 * max(max(pair) for group in points.values() for pair in group)
    limits = (0.7, upper)
    ax.plot(limits, limits, color="0.6", linewidth=0.5, linestyle=":", zorder=1)

    # As in the original renderer, only the displayed x coordinate is jittered.
    rng = np.random.default_rng(0)
    styles = [
        ("#0072B2", "o", r"link A31$\leftrightarrow$B51 (host 0)"),
        ("#D55E00", "s", r"link A29$\leftrightarrow$B52 (host 1)"),
    ]
    for link, (color, marker, label) in enumerate(styles):
        injected, recovered = np.array(points[link], dtype=float).T
        offset = np.exp(rng.normal(0.0, 0.04, size=injected.size))
        ax.plot(injected * offset, recovered, linestyle="none", marker=marker,
                markerfacecolor="none", markeredgecolor=color, markeredgewidth=0.5,
                markersize=2.6, zorder=3, label=label)

    ax.set(xscale="log", yscale="log", xlim=limits, ylim=limits,
           xlabel="Switch A injector's drop count", ylabel="Loss recovered on switch B")
    legend = ax.legend(loc="upper left", frameon=True, framealpha=1.0, edgecolor="black",
                       borderpad=0.3, handletextpad=0.4, fontsize=5.6)
    legend.get_frame().set_linewidth(0.4)
    fig.subplots_adjust(left=0.175, right=0.98, top=0.96, bottom=0.24)
    fig.savefig(output, dpi=400, bbox_inches=None, pad_inches=0.0)
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", help="Output image path, for example reproduced.png")
    render(parser.parse_args().output)
