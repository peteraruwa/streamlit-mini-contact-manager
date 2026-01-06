from typing import List, Optional
from core.models.contact import Contact
from core.utils.validators import (
    is_valid_name,
    is_valid_phone,
    is_valid_email,
)
from storage.json_storage import load_contacts, save_contacts


class ContactService:
    @staticmethod
    def get_all_contacts() -> List[Contact]:
        return load_contacts()

    @staticmethod
    def add_contact(name: str, phone: str, email: str = "") -> Contact:
        if not is_valid_name(name):
            raise ValueError("Name is required.")

        if not is_valid_phone(phone):
            raise ValueError("Phone number is required.")

        if not is_valid_email(email):
            raise ValueError("Invalid email format.")

        contacts = load_contacts()

        # Prevent duplicate phone numbers
        if any(c.phone == phone for c in contacts):
            raise ValueError("A contact with this phone number already exists.")

        contact = Contact.create(name, phone, email)
        contacts.append(contact)
        save_contacts(contacts)

        return contact

    @staticmethod
    def delete_contact(contact_id: str) -> None:
        contacts = load_contacts()
        contacts = [c for c in contacts if c.id != contact_id]
        save_contacts(contacts)

    @staticmethod
    def update_contact(
        contact_id: str,
        name: str,
        phone: str,
        email: str = "",
    ) -> Contact:
        if not is_valid_name(name):
            raise ValueError("Name is required.")

        if not is_valid_phone(phone):
            raise ValueError("Phone number is required.")

        if not is_valid_email(email):
            raise ValueError("Invalid email format.")

        contacts = load_contacts()
        updated_contact: Optional[Contact] = None

        for contact in contacts:
            if contact.id == contact_id:
                contact.name = name.strip()
                contact.phone = phone.strip()
                contact.email = email.strip()
                updated_contact = contact
            elif contact.phone == phone:
                raise ValueError("Another contact already uses this phone number.")

        if not updated_contact:
            raise ValueError("Contact not found.")

        save_contacts(contacts)
        return updated_contact

    @staticmethod
    def search_contacts(query: str) -> List[Contact]:
        query = query.lower().strip()
        if not query:
            return load_contacts()

        return [
            c for c in load_contacts()
            if query in c.name.lower()
            or query in c.phone.lower()
            or query in c.email.lower()
        ]
