from datetime import date


def receipt(name: str, amount: int, kind: str, paid_on: str) -> str:
    """One sentence to send to a member who paid. `paid_on` is text, as in the database.

    receipt("Halima Yusuf", 1500, "contribution", "2026-12-05") returns
    "Umoja received KES 1,500 from Halima Yusuf on 5 December 2026 (contribution). Asante!"
    """
    day = date.fromisoformat(paid_on)
    return f"Umoja received KES {amount:,} from {name} on {day.day} {day:%B %Y} ({kind}). Asante!"
