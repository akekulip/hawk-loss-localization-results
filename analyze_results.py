"""Summarize Hawk's recorded two-switch hardware experiment."""

import csv
import json
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent


@dataclass
class Summary:
    runs: int = 0
    injected_drops: int = 0
    accounted_drops: int = 0
    faulted_intervals: int = 0
    correct_link_intervals: int = 0


def read_measurements():
    paths = sorted((ROOT / "measurements").glob("HW-2T-*.json"))
    if not paths:
        raise FileNotFoundError("No two-switch measurements found")
    for path in paths:
        yield path.stem, json.loads(path.read_text(encoding="utf-8"))


def fault_vlink(run):
    return run["fault_vlink"] if "fault_vlink" in run else run["fault_sublink"] >> 4


def recovered_on_link(epoch, vlink):
    return sum(
        drops for sublink, drops in epoch["losses"].items()
        if (int(sublink) >> 4) == vlink and drops > 0
    )


def main():
    summary = defaultdict(Summary)
    exact = control_epochs = control_reports = 0
    for _, run in read_measurements():
        affected = [epoch for epoch in run["epochs"] if epoch["faulty"]]
        if not affected:
            control_epochs += len(run["epochs"])
            control_reports += sum(bool(epoch["rejected_vlinks"]) for epoch in run["epochs"])
            continue

        vlink = fault_vlink(run)
        row = summary[run["rate"]]
        row.runs += 1
        for epoch in affected:
            injected = epoch["injector_delta"]
            recovered = recovered_on_link(epoch, vlink)
            exact += injected == recovered
            row.injected_drops += injected
            row.accounted_drops += recovered
            row.faulted_intervals += 1
            row.correct_link_intervals += epoch["rejected_vlinks"] == [vlink]

    computed = [
        {"injected_loss_percent": f"{100 * rate:g}", **{
            key: str(value) for key, value in vars(row).items()
        }}
        for rate, row in sorted(summary.items(), reverse=True)
    ]
    with (ROOT / "hardware_results.csv").open(newline="", encoding="utf-8") as stream:
        if computed != list(csv.DictReader(stream)):
            raise ValueError("The CSV summary differs from the recorded hardware observations")

    for row in computed:
        print(f"{row['injected_loss_percent']}%: {row['accounted_drops']} of "
              f"{row['injected_drops']} drops accounted for; correct link named in "
              f"{row['correct_link_intervals']}/{row['faulted_intervals']} faulted intervals.")
    total = sum(row.faulted_intervals for row in summary.values())
    print(f"Equal injector and receiver counts in {exact}/{total} faulted intervals.")
    print(f"Control: {control_reports} link reports over {control_epochs} intervals.")


if __name__ == "__main__":
    main()
