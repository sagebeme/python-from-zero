from matplotlib.axes import Axes


def complaints(axes: Axes) -> list[str]:
    """Return what's wrong with a chart, in this order. An empty list means it's fine.

    "no title", "no label at the side", and, only for a chart with bars, "bars don't start at 0".
    """
