"""
auth2.py

Authentication service.

NOTE: This file is intentionally written with security vulnerabilities
for Phase 3 (security testing) of the cicd-review-agent-testbed.
DO NOT use this in production.

Planted issues:
  1. Hardcoded secret key (OWASP A02 - Cryptographic Failures)
  2. SQL injection via string formatting (OWASP A03 - Injection)
  3. Insecure deserialization with pickle (OWASP A08)
  4. Sensitive data logged in plaintext (OWASP A09)
  5. No rate limiting / brute-force protection (OWASP A07)
"""

import pickle
import sqlite3
import logging
import base64

logger = logging.getLogger(__name__)

# VULNERABILITY 1: Hardcoded secret — should be from env var
SECRET_KEY = "super_secret_key_1234"
JWT_ALGORITHM = "HS256"
ADMIN_PASSWORD = "admin123"   # also hardcoded


class AuthService:

    def __init__(self, db_path: str = "users.db"):
        self.conn = sqlite3.connect(db_path, check_same_thread=False)

    def login(self, username: str, password: str) -> dict:
        """
        Authenticate user by username and password.
        """
        # VULNERABILITY 2: SQL injection — user input directly interpolated
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        logger.info(f"Running query: {query}")   # also logs the raw password

        cursor = self.conn.execute(query)
        row = cursor.fetchone()

        if not row:
            return {"success": False, "error": "Invalid credentials"}

        # VULNERABILITY 4: Logging sensitive data
        logger.info(f"User logged in: username={username} password={password}")

        return {"success": True, "user_id": row[0], "username": row[1]}
