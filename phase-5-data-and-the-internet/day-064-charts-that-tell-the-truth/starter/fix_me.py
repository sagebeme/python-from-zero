"""Kevin's chart. Every number in it is right, and it still lies. Mend kevins_chart, then run this file again."""

from pathlib import Path

import matplotlib
import matplotlib.pyplot as plt
from charts import read_column
from matplotlib.figure import Figure

matplotlib.use("Agg")


def kevins_chart(amounts: dict[str, int]) -> Figure:
    """Return a bar chart of the contributions in each month that shows how big the differences really are."""
    figure, axes = plt.subplots(figsize=(8, 4.5))
    axes.bar(list(amounts), list(amounts.values()), color="tab:red")
    axes.set_ylim(5400, 6100)
    axes.set_title("Contributions crash again and again!")
    return figure


if __name__ == "__main__":
    kevins_chart(read_column("months.csv", "contributions")).savefig(Path("kevin.png"), dpi=150)
    print("Saved kevin.png")
