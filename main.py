from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import uuid

app = FastAPI()

# temporary in-memory storage
cards = []


class GiftCard(BaseModel):
    id: str = None
    name: str
    card_number: str
    pin: str
    balance: float = 0.0


# fake balance function (we will replace later)
def get_balance(card_number: str, pin: str):
    return round((hash(card_number + pin) % 5000) / 100, 2)


@app.post("/add-card")
def add_card(card: GiftCard):
    card.id = str(uuid.uuid4())
    card.balance = get_balance(card.card_number, card.pin)
    cards.append(card)
    return card


@app.get("/cards")
def get_cards():
    total = sum(c.balance for c in cards)
    return {"total": total, "cards": cards}


@app.post("/refresh")
def refresh():
    for c in cards:
        c.balance = get_balance(c.card_number, c.pin)

    return {"message": "refreshed", "cards": cards}