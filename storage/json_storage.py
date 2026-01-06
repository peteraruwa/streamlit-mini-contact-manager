import json
from pathlib import Path
from typing import List
from core.models.contact import Contact


DATA_FILE = Path("data/contacts.json")


def _ensure_file():
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    if not DATA_FILE.exists():
        DATA_FILE.write_text("[]")


def load_contacts() -> List[Contact]:
    _ensure_file()
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        raw_data = json.load(f)
        return [Contact.from_dict(item) for item in raw_data]


def save_contacts(contacts: List[Contact]) -> None:
    _ensure_file()
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump([c.to_dict() for c in contacts], f, indent=2)
