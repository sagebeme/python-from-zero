"""Draw Umoja's money, honestly."""

import csv
from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

matplotlib.use("Agg")  # draw into files, and never open a window

Amounts = dict[str, int]  # such as {"Jan": 5500, "Feb": 5500}


def read_column(path: str, column: str) -> Amounts:
    """Ready to use: return one column of months.csv, by month."""
    with open(path, encoding="utf-8", newline="") as file:
        return {row["month"]: int(row[column]) for row in csv.DictReader(file)}


def running_total(amounts: Amounts) -> Amounts:
    """Return, for each month, the sum of all the months up to it: {"Jan": 5, "Feb": 3} gives {"Jan": 5, "Feb": 8}."""
    total = 0
    totals = {}
    for month, amount in amounts.items():
        total += amount
        totals[month] = total
    return totals


def bar_chart(amounts: Amounts, title: str) -> Figure:
    """Return a figure with one bar for each name in `amounts`.

    It has the title, the label "KES" at the side, and a side axis that starts at 0.
    """
    figure, axes = plt.subplots(figsize=(8, 4.5))
    axes.bar(list(amounts), list(amounts.values()))
    axes.set_title(title)
    axes.set_ylabel("KES")
    axes.set_ylim(bottom=0)
    return figure


def line_chart(lines: dict[str, Amounts], title: str) -> Figure:
    """Return a figure with one line for each name in `lines`, and a legend that says which line is which.

    The title, the label "KES" and the start at 0 are as in bar_chart. Each month has a marker.
    """
    figure, axes = plt.subplots(figsize=(8, 4.5))
    for name, amounts in lines.items():
        axes.plot(list(amounts), list(amounts.values()), marker="o", label=name)
    axes.set_title(title)
    axes.set_ylabel("KES")
    axes.set_ylim(bottom=0)
    axes.legend()
    return figure


def save(figure: Figure, path: Path) -> None:
    """Save the figure as a picture in the file `path`, and close it, so it doesn't stay in memory."""
    figure.savefig(path, dpi=150)
    plt.close(figure)


def main() -> None:
    contributions = read_column("months.csv", "contributions")
    welfare = read_column("months.csv", "welfare")
    save(bar_chart(contributions, "Contributions in each month of 2026"), Path("bars.png"))
    lines = {"Contributions": running_total(contributions), "Welfare": running_total(welfare)}
    save(line_chart(lines, "Money paid in since January 2026"), Path("lines.png"))
    print("Saved bars.png and lines.png")


if __name__ == "__main__":
    main()
