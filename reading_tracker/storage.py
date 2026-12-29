import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "books.json"


def load_books():
    DATA_FILE.parent.mkdir(exist_ok=True)

    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_books(books):
    DATA_FILE.parent.mkdir(exist_ok=True)

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=4)