import sqlite3


def who_missed(db: sqlite3.Connection, meeting: str) -> list[str]:
    """The names of the members with no contribution on the day `meeting` ("2026-11-14"), from A to Z."""
    rows = db.execute(
        """
        SELECT name FROM members
        WHERE id NOT IN (SELECT member_id FROM payments WHERE kind = 'contribution' AND paid_on = ?)
        ORDER BY name
        """,
        (meeting,),
    )
    return [name for (name,) in rows]
