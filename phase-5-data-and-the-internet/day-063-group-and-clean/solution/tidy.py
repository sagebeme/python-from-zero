"""Clean Njeri's payments, then answer the treasurer's questions."""

import pandas as pd


def clean(payments: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return two new tables: the good payments, and the ones without an amount, for a person to look at.

    In both, kind is in small letters without spaces around it, and a payment whose M-Pesa code was there before is left
    out. Payments without a code are cash, and all of them stay. In the good ones, amount is a whole number.
    """
    tidy = payments.assign(kind=payments["kind"].str.strip().str.lower())
    repeated = tidy["code"].notna() & tidy["code"].duplicated()
    tidy = tidy[~repeated]
    missing = tidy["amount"].isna()
    return tidy[~missing].astype({"amount": "int64"}), tidy[missing]


def member_totals(payments: pd.DataFrame, members: pd.DataFrame) -> pd.DataFrame:
    """Return a table with the columns name and total: what every member paid, in the order of `members`.

    A member without payments has 0. The totals are whole numbers. The two tables share the column phone.
    """
    totals = payments.groupby("phone", as_index=False)["amount"].sum()
    table = members.merge(totals, on="phone", how="left").rename(columns={"amount": "total"})
    return table[["name", "total"]].fillna({"total": 0}).astype({"total": "int64"})


def month_table(payments: pd.DataFrame) -> pd.DataFrame:
    """Return the totals with a row for each month ("2026-10") and a column for each kind. Nothing paid is 0."""
    with_month = payments.assign(month=payments["paid_on"].dt.strftime("%Y-%m"))
    return with_month.pivot_table(index="month", columns="kind", values="amount", aggfunc="sum", fill_value=0)


def main() -> None:
    raw = pd.read_csv("payments.csv", parse_dates=["paid_on"], dtype={"phone": "str"})
    members = pd.read_csv("members.csv", dtype={"phone": "str"})
    good, unclear = clean(raw)
    print(f"{len(raw)} rows: {len(good)} good, {len(unclear)} without an amount")
    print(unclear)
    print(member_totals(good, members).sort_values("total", ascending=False).head(3))
    print(month_table(good))
    print(f"Total: KES {good['amount'].sum():,}")


if __name__ == "__main__":
    main()
