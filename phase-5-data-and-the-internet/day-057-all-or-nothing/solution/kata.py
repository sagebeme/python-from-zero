import sqlite3


def not_paid(db: sqlite3.Connection, paid_on: str) -> list[str]:
    """Return the names of the members with no contribution on the day `paid_on`, by name."""
    rows = db.execute(
        "SELECT members.name FROM members LEFT JOIN payments"
        " ON payments.member_id = members.id AND payments.kind = 'contribution' AND payments.paid_on = ?"
        " WHERE payments.id IS NULL ORDER BY members.name",
        (paid_on,),
    )
    return [name for (name,) in rows]
