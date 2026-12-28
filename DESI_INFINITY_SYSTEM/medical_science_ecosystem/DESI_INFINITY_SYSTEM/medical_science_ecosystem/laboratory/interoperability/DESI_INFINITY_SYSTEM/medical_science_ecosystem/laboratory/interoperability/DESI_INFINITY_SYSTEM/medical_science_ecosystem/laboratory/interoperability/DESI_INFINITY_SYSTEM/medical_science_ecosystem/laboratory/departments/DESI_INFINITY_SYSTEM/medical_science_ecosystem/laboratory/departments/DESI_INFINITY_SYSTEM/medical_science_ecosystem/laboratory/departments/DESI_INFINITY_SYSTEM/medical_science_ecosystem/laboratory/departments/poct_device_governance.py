"""DESI∞ INFINITY SYSTEM V6.2.0 — Point-of-Care Testing operator & lot lockout guard."""

from typing import Dict


def authorize_poct_test(
    device_id: str,
    operator_certified: bool,
    qc_passed_today: bool,
    lot_expired: bool,
) -> Dict[str, object]:
    allowed = operator_certified and qc_passed_today and not lot_expired
    reasons = []
    if not operator_certified:
        reasons.append("OPERATOR_CERT_EXPIRED")
    if not qc_passed_today:
        reasons.append("DAILY_QC_MISSING")
    if lot_expired:
        reasons.append("REAGENT_LOT_EXPIRED")
    return {"device_id": device_id, "allowed": allowed, "lockout_reasons": reasons}
