
"""Thread-safe request rate limiting."""

from collections import defaultdict, deque
from threading import RLock
from time import monotonic


class RateLimiter:
    def __init__(self, limit=60, window_seconds=60):
        if not isinstance(limit, int) or limit < 1:
            raise ValueError("Limit must be positive.")

        if window_seconds <= 0:
            raise ValueError("Window must be positive.")

        self.limit = limit
        self.window = float(window_seconds)
        self._requests = defaultdict(deque)
        self._lock = RLock()

    def allow(self, identity):
        if not isinstance(identity, str) or not identity:
            raise ValueError("Identity must not be empty.")

        now = monotonic()

        with self._lock:
            requests = self._requests[identity]

            while requests and now - requests[0] >= self.window:
                requests.popleft()

            if len(requests) >= self.limit:
                return False

            requests.append(now)
            return True

    def reset(self, identity):
        with self._lock:
            self._requests.pop(identity, None)
