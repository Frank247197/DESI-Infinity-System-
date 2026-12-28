"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Enforces fair-share compute unit limits across tenants.
"""

from typing import Dict


def check_tenant_quota(used_cu: float, allocated_cu: float) -> Dict[str, object]:
    remaining = max(0.0, allocated_cu - used_cu)
    return {"used_cu": used_cu, "allocated_cu": allocated_cu, "remaining_cu": round(remaining, 3), "allowed": used_cu <= allocated_cu}
