"""Compare packet accounting with link identification. Philip Akekudaga."""
from pathlib import Path
import csv

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
INK = "#172f45"
BLUE = "#226896"
ORANGE = "#b34e1f"
MUTED = "#546676"


def read_rows(filename):
    with (ROOT / filename).open(newline="", encoding="utf-8") as source:
        return list(csv.DictReader(source))


def percentage(part, total):
    if total <= 0 or not 0 <= part <= total:
        raise ValueError(f"Invalid measurement: {part}/{total}")
    return 100 * part / total


def main():
    rows = read_rows("hardware_results.csv")
    metrics = [
        ("Packets accounted for", "accounted_drops", "injected_drops", BLUE),
        ("Intervals naming the faulty link", "correct_link_intervals", "faulted_intervals", ORANGE),
    ]
    fig, axes = plt.subplots(1, 2, figsize=(9, 3.7), sharey=True)
    fig.subplots_adjust(left=.14, right=.96, top=.71, bottom=.28, wspace=.28)
    fig.suptitle("Measuring loss and identifying the faulty link", x=.045, ha="left",
                 fontsize=18, color=INK, fontweight="bold")
    for ax, (title, part_key, total_key, color) in zip(axes, metrics):
        ax.set_title(title, fontsize=11, loc="left", color=INK)
        for y, row in enumerate(rows):
            part, total = int(row[part_key]), int(row[total_key])
            pct = percentage(part, total)
            ax.barh(y, 100, height=.38, color="#e9eef2")
            ax.barh(y, pct, height=.38, color=color)
            ax.text(96 if pct > 65 else 4, y, f"{part}/{total}",
                    ha="right" if pct > 65 else "left", va="center",
                    color="white" if pct > 65 else INK, fontweight="bold")
            print(f"{row['injected_loss_percent']}% loss, {title}: {part}/{total} ({pct:.0f}%)")
        ax.set(xlim=(0, 100), ylim=(len(rows)-.5, -.5), xticks=[0, 50, 100])
        ax.set_xticklabels(["0%", "50%", "100%"])
        ax.set_yticks(range(len(rows)), [r["injected_loss_percent"]+"% loss" for r in rows])
        ax.spines[:].set_visible(False)
        ax.tick_params(axis="both", length=0, colors=MUTED)
    fig.text(.045, .09, "Two Tofino-1 switches, one faulty link. Labels show the numerator and denominator.",
             color=MUTED, fontsize=10)
    fig.text(.96, .018, "Philip Akekudaga", ha="right", fontsize=8, color=MUTED)
    fig.savefig(ROOT / "results.png", dpi=180, facecolor="white", metadata={"Author": "Philip Akekudaga"})


if __name__ == "__main__":
    main()
