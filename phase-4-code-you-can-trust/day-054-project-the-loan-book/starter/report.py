"""The life of one loan, day by day. This file is finished. It works as soon as loans.py and months.py do."""

from datetime import date

from loans import LoanBook, LoanRefused


def main() -> None:
    book = LoanBook({"Halima Yusuf": 4000, "Kevin Mutua": 1500})
    loan = book.lend("Halima Yusuf", 9000, date(2026, 12, 12))
    print(f"{loan.given}  Halima borrows KES {loan.amount:,}. Interest: KES {loan.interest:,}. Due: {loan.due}")

    left = book.repay("Halima Yusuf", 6000, date(2027, 2, 13))
    print(f"2027-02-13  She pays KES 6,000. Still owed: KES {left:,}")

    for today in (date(2027, 3, 12), date(2027, 3, 13), date(2027, 4, 13)):
        print(f"{today}  Fines: KES {loan.fines(today):,}. Owed: KES {loan.owed(today):,}")

    try:
        book.repay("Halima Yusuf", 5000, date(2027, 4, 13))
    except LoanRefused as error:
        print(f"2027-04-13  Refused: {error}")

    left = book.repay("Halima Yusuf", 4300, date(2027, 4, 13))
    print(f"2027-04-13  She pays KES 4,300. Still owed: KES {left:,}")


if __name__ == "__main__":
    main()
