from datetime import datetime, timedelta, timezone


class LaboratoryTimerManager:
    def __init__(self):
        self.version = "V6.2.0"
        self.timers: dict[str, dict[str, object]] = {}

    def start_timer(self, timer_id: str, label: str, duration_seconds: int, equipment_id: str | None = None) -> dict[str, object]:
        now = datetime.now(timezone.utc)
        end_at = now + timedelta(seconds=max(1, duration_seconds))
        record = {
            "timer_id": timer_id,
            "label": label,
            "equipment_id": equipment_id,
            "started_utc": now.isoformat(),
            "target_end_utc": end_at.isoformat(),
            "duration_seconds": duration_seconds,
            "state": "running",
            "version": self.version,
        }
        self.timers[timer_id] = record
        return record

    def complete_timer(self, timer_id: str) -> dict[str, object]:
        rec = self.timers.get(timer_id)
        if not rec:
            return {"version": self.version, "found": False, "timer_id": timer_id}
        rec["state"] = "completed"
        rec["completed_utc"] = datetime.now(timezone.utc).isoformat()
        return rec
