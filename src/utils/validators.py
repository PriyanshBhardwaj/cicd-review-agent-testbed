"""
src/utils/validators.py

Input validation helpers. Clean code for happy path test.
"""

import re
from typing import Optional


EMAIL_REGEX = re.compile(r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
USERNAME_REGEX = re.compile(r"^[a-zA-Z0-9_]{3,32}$")


def validate_email(email: str) -> Optional[str]:
    """
    Validate email format.
    Returns None if valid, error message string if invalid.
    """
    if not email or not isinstance(email, str):
        return "Email must be a non-empty string"
    if not EMAIL_REGEX.match(email.strip()):
        return f"Invalid email format: {email!r}"
    return None


def validate_username(username: str) -> Optional[str]:
    """
    Validate username: 3-32 chars, alphanumeric + underscore only.
    Returns None if valid, error message string if invalid.
    """
    if not username or not isinstance(username, str):
        return "Username must be a non-empty string"
    if not USERNAME_REGEX.match(username):
        return "Username must be 3-32 characters: letters, numbers, underscores only"
    return None
