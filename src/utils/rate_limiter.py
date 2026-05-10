"""
src/utils/rate_limiter.py

Token bucket rate limiter.

NOTE: This is new code added with ZERO test coverage.
Used for Phase 5 (missing tests) of the cicd-review-agent-testbed.
The test coverage agent should detect missing tests and generate skeletons.
"""

import time
from threading import Lock
from typing import Dict


class RateLimiter:
    """
    Token bucket rate limiter.

    Each key (e.g. user_id or IP) gets its own bucket.
    Tokens replenish at a fixed rate. A request consumes one token.
    If the bucket is empty, the request is denied.
    """

    def __init__(self, rate: float, capacity: int):
        """
        Args:
            rate: Tokens replenished per second.
            capacity: Maximum tokens per bucket.
        """
        self.rate = rate
        self.capacity = capacity
        self._buckets: Dict[str, dict] = {}
        self._lock = Lock()

    def _get_bucket(self, key: str) -> dict:
        if key not in self._buckets:
            self._buckets[key] = {
                "tokens": float(self.capacity),
                "last_refill": time.monotonic(),
            }
        return self._buckets[key]

    def _refill(self, bucket: dict) -> None:
        now = time.monotonic()
        elapsed = now - bucket["last_refill"]
        bucket["tokens"] = min(
            self.capacity,
            bucket["tokens"] + elapsed * self.rate,
        )
        bucket["last_refill"] = now

    def allow(self, key: str) -> bool:
        """
        Check if a request for `key` is allowed.
        Consumes one token if allowed.
        Returns True if allowed, False if rate limited.
        """
        with self._lock:
            bucket = self._get_bucket(key)
            self._refill(bucket)
            if bucket["tokens"] >= 1.0:
                bucket["tokens"] -= 1.0
                return True
            return False

    def remaining(self, key: str) -> float:
        """Return the current token count for a key (read-only)."""
        with self._lock:
            bucket = self._get_bucket(key)
            self._refill(bucket)
            return bucket["tokens"]

    def reset(self, key: str) -> None:
        """Reset the bucket for a key (e.g. after successful auth)."""
        with self._lock:
            if key in self._buckets:
                del self._buckets[key]
