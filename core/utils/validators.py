import re


def is_valid_name(name: str) -> bool:
    return bool(name.strip())


def is_valid_phone(phone: str) -> bool:
    return bool(phone.strip())


def is_valid_email(email: str) -> bool:
    if not email:
        return True  # optional field
    pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
    return re.match(pattern, email) is not None
