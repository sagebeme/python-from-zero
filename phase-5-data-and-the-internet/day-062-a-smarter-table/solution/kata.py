import pandas as pd


def longest_name(names: pd.Series) -> str:
    """Return the longest name in a column of names. When two are equally long, the first one."""
    return names.loc[names.str.len().idxmax()]
