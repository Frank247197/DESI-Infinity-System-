
"""Thread-safe runtime performance counters."""

from collections import defaultdict
from threading import RLock
from time import perf_counter


class RuntimeMetrics:
    def __init__(self):
        self._counters = defaultdict(int)
        self._durations = defaultdict(list)
        self._lock = RLock()

    def increment(self, name, amount=1):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("Metric amount must be numeric.")

        with self._lock:
            self._counters[name] += amount
            return self._counters[name]

    def record_duration(self, name, seconds):
        if seconds < 0:
            raise ValueError("Duration cannot be negative.")

        with self._lock:
            self._durations[name].append(float(seconds))

    def snapshot(self):
        with self._lock:
            durations = {
                name: {
                    "count": len(values),
                    "total_seconds": sum(values),
                    "average_seconds": (
                        sum(values) / len(values) if values else 0
                    ),
                }
                for name, values in self._durations.items()
            }

            return {
                "counters": dict(self._counters),
                "durations": durations,
            }

    def measure(self, name):
        return _Measurement(self, name)


class _Measurement:
    def __init__(self, metrics, name):
        self.metrics = metrics
        self.name = name
        self.started = None

    def __enter__(self):
        self.started = perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        elapsed = perf_counter() - self.started
        self.metrics.record_duration(self.name, elapsed)
        return False
