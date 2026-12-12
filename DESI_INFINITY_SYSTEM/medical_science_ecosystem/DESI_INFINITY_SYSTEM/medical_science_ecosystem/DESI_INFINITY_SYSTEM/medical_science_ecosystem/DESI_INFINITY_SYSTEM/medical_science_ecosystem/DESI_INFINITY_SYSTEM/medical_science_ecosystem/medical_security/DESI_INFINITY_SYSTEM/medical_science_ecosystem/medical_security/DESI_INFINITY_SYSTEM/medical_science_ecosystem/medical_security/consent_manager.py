from datetime import datetime, timezone


class ConsentManager:
    def __init__(self):
        self.version = "V6.2.0"
        self._records: dict[str, dict[str, object]] = {}

    def grant_consent(self, subject_token: str, scope: str) -> dict[str, object]:
        rec = {
            "subject_token": subject_token,
            "scope": scope,
            "granted": True,
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "version": self.version,
        }
        self._records[f"{subject_token}:{scope}"] = rec
        return rec

    def verify_consent(self, subject_token: str, scope: str) -> bool:
        return bool(self._records.get(f"{subject_token}:{scope}", {}).get("granted", False))
