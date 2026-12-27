"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Non-autonomous critical-value escalation record (requires human/clinical review).
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class EscalationNotice:
    analyte: str
    value: float
    severity: str
    autonomous_action_permitted: bool
    audit_tag: str


def build_escalation_notice(analyte: str, value: float, low_crit: float, high_crit: float) -> EscalationNotice:
    if value <= low_crit:
        severity = "CRITICAL_LOW"
    elif value >= high_crit:
        severity = "CRITICAL_HIGH"
    else:
        severity = "NON_CRITICAL"

    return EscalationNotice(
        analyte=analyte,
        value=value,
        severity=severity,
        autonomous_action_permitted=False,
        audit_tag="MedicalAuditLogger:ATLAS_MED_LAB_V6_2_0",
    )
