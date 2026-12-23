"""Umoja's payments of 2026 as a pandas table."""

import pandas as pd


def read_payments(path: str) -> pd.DataFrame:
    """Return the payments in the CSV file `path`. paid_on becomes a date, and phone stays text."""
    return pd.read_csv(path, parse_dates=["paid_on"], dtype={"phone": "str"})


def choose(payments: pd.DataFrame, kind: str, start: str, end: str) -> pd.DataFrame:
    """Return the payments of one kind made from `start` to `end`, both days included. Dates are YYYY-MM-DD."""
    return payments[(payments["kind"] == kind) & (payments["paid_on"] >= start) & (payments["paid_on"] <= end)]


def with_month(payments: pd.DataFrame) -> pd.DataFrame:
    """Return a new table with one more column, month, such as "2026-01". `payments` itself stays as it is."""
    return payments.assign(month=payments["paid_on"].dt.strftime("%Y-%m"))


def correct(payments: pd.DataFrame, code: str, amount: int) -> pd.DataFrame:
    """Return a new table in which the payment with this M-Pesa code has the right amount.

    `payments` itself stays as it is. Raises ValueError when no payment has this code.
    """
    wanted = payments["code"] == code
    if not wanted.any():
        raise ValueError(f"no payment has the code {code}")
    new = payments.copy()
    new.loc[wanted, "amount"] = amount
    return new


def main() -> None:
    payments = read_payments("payments.csv")
    print(payments.head())
    print(f"{len(payments)} payments, KES {payments['amount'].sum():,}")
    fines = choose(payments, "fine", "2026-10-01", "2026-12-31")
    print(f"Fines from October to December: {len(fines)}, KES {fines['amount'].sum():,}")
    print(with_month(payments)["month"].value_counts().sort_index().tail(3))


if __name__ == "__main__":
    main()
