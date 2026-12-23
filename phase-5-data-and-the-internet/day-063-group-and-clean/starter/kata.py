import pandas as pd


def shares(payments: pd.DataFrame) -> dict[str, float]:
    """Return how many percent of all the money each kind is, rounded to one decimal, the biggest first."""
