from dataclasses import dataclass, asdict
from typing import Optional
import uuid


@dataclass
class Contact:
    id: str
    name: str
    phone: str
    email: Optional[str] = ""

    @staticmethod
    def create(name: str, phone: str, email: str = "") -> "Contact":
        return Contact(
            id=str(uuid.uuid4()),
            name=name.strip(),
            phone=phone.strip(),
            email=email.strip()
        )

    def to_dict(self) -> dict:
        return asdict(self)

    @staticmethod
    def from_dict(data: dict) -> "Contact":
        return Contact(
            id=data["id"],
            name=data["name"],
            phone=data["phone"],
            email=data.get("email", "")
        )
