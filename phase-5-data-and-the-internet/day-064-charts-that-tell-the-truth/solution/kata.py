from matplotlib.axes import Axes


def complaints(axes: Axes) -> list[str]:
    """Return what's wrong with a chart, in this order. An empty list means it's fine.

    "no title", "no label at the side", and, only for a chart with bars, "bars don't start at 0".
    """
    found = []
    if not axes.get_title():
        found.append("no title")
    if not axes.get_ylabel():
        found.append("no label at the side")
    if axes.patches and axes.get_ylim()[0] != 0:
        found.append("bars don't start at 0")
    return found
