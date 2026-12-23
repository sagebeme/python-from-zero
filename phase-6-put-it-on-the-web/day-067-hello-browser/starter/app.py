"""Umoja on the web: the first four addresses."""

from fastapi import FastAPI

app = FastAPI(title="Umoja Savings Group")

NAMES = [
    "Atieno Odhiambo", "Ouma Okello", "Njeri Kamau", "Kevin Mutua", "Halima Yusuf", "Achieng Were",
    "Baraka Mwangi", "Wanjiku Njoroge", "Otieno Ochieng", "Zawadi Ali", "Kiptoo Cheruiyot", "Musa Hassan",
]  # fmt: skip

# 1. GET / answers {"message": "Karibu Umoja!"}

# 2. GET /fines?late=2&absent=1 answers {"total": 200}

# 3. GET /members?search=ot answers {"members": [...]}

# 4. GET /members/5 answers {"number": 5, "name": "Halima Yusuf"}
