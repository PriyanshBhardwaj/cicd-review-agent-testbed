"""
src/users/user_service.py

User management service. Clean, well-documented code.
Used in Phase 1 (happy path) test.
"""

from dataclasses import dataclass
from typing import Optional
import hashlib
import os


@dataclass
class User:
    """Represents an application user."""
    user_id: str
    username: str
    email: str
    is_active: bool = True


class UserRepository:
    """
    In-memory user store. Replace with DB adapter in production.
    """

    def __init__(self):
        self._store: dict[str, User] = {}

    def save(self, user: User) -> User:
        """Persist a user and return it."""
        self._store[user.user_id] = user
        return user

    def find_by_id(self, user_id: str) -> Optional[User]:
        """Return user by ID, or None if not found."""
        return self._store.get(user_id)

    def find_by_email(self, email: str) -> Optional[User]:
        """Return user by email, or None if not found."""
        for user in self._store.values():
            if user.email == email:
                return user
        return None

    def delete(self, user_id: str) -> bool:
        """Remove a user. Returns True if deleted, False if not found."""
        if user_id in self._store:
            del self._store[user_id]
            return True
        return False


class UserService:
    """
    Business logic for user management.
    """

    def __init__(self, repo: UserRepository):
        self._repo = repo

    def register(self, username: str, email: str) -> User:
        """
        Register a new user with a generated ID.
        Raises ValueError if email already exists.
        """
        if self._repo.find_by_email(email):
            raise ValueError(f"Email already registered: {email}")

        user_id = hashlib.sha256(
            f"{username}{email}{os.urandom(16).hex()}".encode()
        ).hexdigest()[:16]

        user = User(user_id=user_id, username=username, email=email)
        return self._repo.save(user)

    def deactivate(self, user_id: str) -> User:
        """
        Deactivate a user account without deleting it.
        Raises LookupError if user not found.
        """
        user = self._repo.find_by_id(user_id)
        if not user:
            raise LookupError(f"User not found: {user_id}")
        user.is_active = False
        return self._repo.save(user)
