import re


def validate_email(email):
    """Return whether email has a basic valid address shape."""
    return bool(re.fullmatch(r"[^\s@]+@[^\s@]+\.[^\s@]+", email or ""))
