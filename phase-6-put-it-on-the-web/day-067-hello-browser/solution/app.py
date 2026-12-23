"""Umoja on the web: the first four addresses."""

from fastapi import FastAPI, HTTPException

app = FastAPI(title="Umoja Savings Group")

NAMES = [
    "Atieno Odhiambo", "Ouma Okello", "Njeri Kamau", "Kevin Mutua", "Halima Yusuf", "Achieng Were",
    "Baraka Mwangi", "Wanjiku Njoroge", "Otieno Ochieng", "Zawadi Ali", "Kiptoo Cheruiyot", "Musa Hassan",
]  # fmt: skip


@app.get("/")
def home() -> dict[str, str]:
    """Greet the visitor."""
    return {"message": "Karibu Umoja!"}


@app.get("/fines")
def fines(late: int = 0, absent: int = 0) -> dict[str, int]:
    """Add up the fines: 50 shillings each time late, 100 each time absent."""
    return {"total": 50 * late + 100 * absent}


@app.get("/members")
def members(search: str = "") -> dict[str, list[str]]:
    """The names that contain `search`, capital letters or not. Without `search`, all of them."""
    return {"members": [name for name in NAMES if search.lower() in name.lower()]}


@app.get("/members/{number}")
def member(number: int) -> dict[str, int | str]:
    """One member, by number. The first member is number 1."""
    if not 1 <= number <= len(NAMES):
        raise HTTPException(status_code=404, detail="There is no member with that number.")
    return {"number": number, "name": NAMES[number - 1]}
