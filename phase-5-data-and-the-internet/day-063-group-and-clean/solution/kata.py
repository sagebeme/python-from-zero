import pandas as pd


def shares(payments: pd.DataFrame) -> dict[str, float]:
    """Return how many percent of all the money each kind is, rounded to one decimal, the biggest first."""
    totals = payments.groupby("kind")["amount"].sum().sort_values(ascending=False)
    return (totals / totals.sum() * 100).round(1).to_dict()
