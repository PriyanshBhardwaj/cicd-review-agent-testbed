"""
tests/test_user_service.py

Tests for UserService. Used in Phase 1 (happy path).
"""

import pytest
from src.users.user_service import User, UserRepository, UserService


@pytest.fixture
def service():
    return UserService(repo=UserRepository())


def test_register_creates_user(service):
    user = service.register("alice", "alice@example.com")
    assert user.username == "alice"
    assert user.email == "alice@example.com"
    assert user.is_active is True
    assert len(user.user_id) == 16


def test_register_duplicate_email_raises(service):
    service.register("alice", "alice@example.com")
    with pytest.raises(ValueError, match="already registered"):
        service.register("alice2", "alice@example.com")


def test_deactivate_user(service):
    user = service.register("bob", "bob@example.com")
    deactivated = service.deactivate(user.user_id)
    assert deactivated.is_active is False


def test_deactivate_missing_user_raises(service):
    with pytest.raises(LookupError):
        service.deactivate("nonexistent-id")
