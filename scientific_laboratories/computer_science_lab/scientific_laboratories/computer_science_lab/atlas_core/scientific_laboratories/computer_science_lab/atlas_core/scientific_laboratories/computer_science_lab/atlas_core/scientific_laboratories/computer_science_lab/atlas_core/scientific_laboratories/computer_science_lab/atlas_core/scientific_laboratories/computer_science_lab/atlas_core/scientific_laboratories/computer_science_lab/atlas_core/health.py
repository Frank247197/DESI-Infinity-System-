
"""Core health and operational status."""

from dataclasses import dataclass, field
from datetime import datetime, timezone


@dataclass
class HealthMonitor:
    checks: dict = field(default_factory=dict)

    def record(self, component: str, healthy: bool, detail=""):
        self.checks[component] = {
            "healthy": bool(healthy),
            "detail": str(detail),
            "updated_at": datetime.now(
                timezone.utc
            ).isoformat(),
        }

    def status(self):
        if not self.checks:
            return "UNKNOWN"

        return (
            "HEALTHY"
            if all(item["healthy"] for item in self.checks.values())
            else "DEGRADED"
        )

    def report(self):
        return {
            "status": self.status(),
            "components": dict(self.checks),
        }


def self_test():
    monitor = HealthMonitor()
    monitor.record("registry", True, "Operational")
    assert monitor.status() == "HEALTHY"
    monitor.record("runtime", False, "Unavailable")
    assert monitor.status() == "DEGRADED"
    print("health: OK")
    return True


if __name__ == "__main__":
    self_test()
