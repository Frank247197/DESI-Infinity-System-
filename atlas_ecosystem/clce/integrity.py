
"""Content integrity verification for CLCE records."""

import hashlib
import json
from typing import Any


class IntegrityManager:
    @staticmethod
    def digest(data: Any) -> str:
        encoded = json.dumps(
            data,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
        ).encode("utf-8")
        return hashlib.sha256(encoded).hexdigest()

    @classmethod
    def create_record(cls, data: Any) -> dict:
        return {
            "payload": data,
            "sha256": cls.digest(data),
            "algorithm": "SHA-256",
        }

    @classmethod
    def verify_record(cls, record: dict) -> bool:
        if not isinstance(record, dict):
            return False

        payload = record.get("payload")
        expected = record.get("sha256")

        if not isinstance(expected, str):
            return False

        actual = cls.digest(payload)
        return hashlib.compare_digest(actual, expected) if hasattr(
            hashlib, "compare_digest"
        ) else actual == expected
