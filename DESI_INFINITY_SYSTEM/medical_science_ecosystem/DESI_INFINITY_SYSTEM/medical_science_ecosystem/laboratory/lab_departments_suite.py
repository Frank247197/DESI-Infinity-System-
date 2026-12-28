"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Consolidated specialty departments: Blood Bank, Immunology, Molecular/qPCR/NGS,
POCT governance, and Digital Pathology sign-off queue (simulation only).
"""

from dataclasses import dataclass, field
from typing import Dict, List, Sequence

_COMPATIBLE_RBC: Dict[str, List[str]] = {
    "O-": ["O-"],
    "O+": ["O-", "O+"],
    "A-": ["O-", "A-"],
    "A+": ["O-", "O+", "A-", "A+"],
    "B-": ["O-", "B-"],
    "B+": ["O-", "O+", "B-", "B+"],
    "AB-": ["O-", "A-", "B-", "AB-"],
    "AB+": ["O-", "O+", "A-", "A+", "B-", "B+", "AB-", "AB+"],
}


def is_rbc_compatible(recipient_type: str, donor_type: str) -> bool:
    return donor_type.strip().upper() in _COMPATIBLE_RBC.get(recipient_type.strip().upper(), [])


@dataclass
class MassiveTransfusionDrill:
    drill_id: str
    rbc_units: int = 0
    ffp_units: int = 0
    platelets_units: int = 0
    adverse_reactions: List[str] = field(default_factory=list)

    def issue_pack(self, rbc: int = 1, ffp: int = 1, platelets: int = 1) -> Dict[str, int]:
        self.rbc_units += max(0, rbc)
        self.ffp_units += max(0, ffp)
        self.platelets_units += max(0, platelets)
        return {"rbc": self.rbc_units, "ffp": self.ffp_units, "platelets": self.platelets_units}


def interpret_serology_cutoff(assay_name: str, sco: float, low: float = 0.9, high: float = 1.1) -> Dict[str, object]:
    if sco < low:
        status = "NON_REACTIVE"
    elif sco <= high:
        status = "EQUIVOCAL_REPEAT"
    else:
        status = "REACTIVE_CONFIRM"
    return {"assay": assay_name, "sco": sco, "status": status, "requires_human_review": status != "NON_REACTIVE"}


def evaluate_qpcr_run(run_id: str, target_ct: float, pos_ctrl_ct: float, ntc_undetermined: bool, max_ct: float = 32.0) -> Dict[str, object]:
    contamination = not ntc_undetermined
    valid = (pos_ctrl_ct <= max_ct) and not contamination
    return {"run_id": run_id, "target_ct": target_ct, "contamination": contamination, "valid_run": valid}


def summarize_ngs_coverage(depths: Sequence[float], min_depth: float = 30.0) -> Dict[str, float]:
    if not depths:
        return {"mean_depth": 0.0, "pass_ratio": 0.0}
    return {
        "mean_depth": round(sum(depths) / len(depths), 2),
        "pass_ratio": round(sum(1 for d in depths if d >= min_depth) / len(depths), 4),
    }


def authorize_poct_test(device_id: str, operator_certified: bool, qc_passed_today: bool, lot_expired: bool) -> Dict[str, object]:
    reasons = []
    if not operator_certified:
        reasons.append("OPERATOR_CERT_EXPIRED")
    if not qc_passed_today:
        reasons.append("DAILY_QC_MISSING")
    if lot_expired:
        reasons.append("REAGENT_LOT_EXPIRED")
    return {"device_id": device_id, "allowed": not reasons, "lockout_reasons": reasons}


@dataclass
class PathologyCase:
    case_id: str
    blocks: List[str] = field(default_factory=list)
    second_read_required: bool = True
    attending_signed_off: bool = False

    def sign_off(self, attending_id: str) -> Dict[str, object]:
        if self.second_read_required and not attending_id.strip():
            return {"case_id": self.case_id, "signed": False, "reason": "MISSING_ATTENDING_ID"}
        self.attending_signed_off = True
        return {"case_id": self.case_id, "signed": True, "attending_id": attending_id}
