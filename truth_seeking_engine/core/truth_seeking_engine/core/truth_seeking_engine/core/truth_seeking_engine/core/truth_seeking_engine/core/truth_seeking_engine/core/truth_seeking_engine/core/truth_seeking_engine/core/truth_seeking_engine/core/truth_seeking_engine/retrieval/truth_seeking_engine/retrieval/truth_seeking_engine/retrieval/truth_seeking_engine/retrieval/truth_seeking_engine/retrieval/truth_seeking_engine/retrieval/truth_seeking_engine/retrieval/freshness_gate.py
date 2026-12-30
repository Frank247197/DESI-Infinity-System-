"""DESI∞ INFINITY SYSTEM V6.2.0 — Enforces recency checks on mutable topics."""

from typing import Dict


def check_recency_gate(is_mutable_topic: bool, age_days: float, max_age_days: float = 14.0) -> Dict[str, object]:
    requires_refresh = is_mutable_topic and age_days > max_age_days
    return {"requires_refresh": requires_refresh, "age_days": age_days, "max_age_days": max_age_days}
