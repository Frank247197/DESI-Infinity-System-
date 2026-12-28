
"""Internal event communication system."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from threading import RLock
from typing import Any, Callable


@dataclass(frozen=True)
class Event:
    name: str
    source: str
    payload: dict = field(default_factory=dict)
    timestamp: str = field(
        default_factory=lambda: datetime.now(
            timezone.utc
        ).isoformat()
    )


class EventBus:
    def __init__(self):
        self._subscribers = {}
        self._lock = RLock()

    def subscribe(self, event_name: str, callback: Callable):
        if not callable(callback):
            raise TypeError("Subscriber must be callable")

        with self._lock:
            self._subscribers.setdefault(event_name, []).append(callback)

    def publish(self, event: Event):
        with self._lock:
            subscribers = tuple(
                self._subscribers.get(event.name, [])
            )

        results = []
        for callback in subscribers:
            results.append(callback(event))

        return results

    def unsubscribe(self, event_name, callback):
        with self._lock:
            listeners = self._subscribers.get(event_name, [])
            if callback in listeners:
                listeners.remove(callback)
                return True
        return False


def self_test():
    bus = EventBus()
    received = []
    bus.subscribe("core.started", received.append)
    bus.publish(Event("core.started", "test"))
    assert len(received) == 1
    print("events: OK")
    return True


if __name__ == "__main__":
    self_test()
