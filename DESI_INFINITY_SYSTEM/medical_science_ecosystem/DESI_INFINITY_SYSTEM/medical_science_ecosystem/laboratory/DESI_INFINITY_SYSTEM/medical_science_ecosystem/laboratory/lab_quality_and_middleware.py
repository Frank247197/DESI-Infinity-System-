"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Consolidated QC statistics, cold-chain audit, autoverification, and CAPA tickets.
"""

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Sequence


def westgard_check(values: Sequence[float]) -> Dict[str, object]:
    if len(values) < 2:
        raise ValueError("At least two QC points are required.")
    mean = sum(values) / len(values)
    sd = (sum((x - mean) ** 2 for x in values) / (len(values) - 1)) ** 0.5
    z_scores = [0.0 if sd == 0.0 else round((x - mean) / sd, 3) for x in values]
    latest_z = z_scores[-1]
    flags: List[str] = []
    if abs(latest_z) >= 3.0:
        flags.append("1_3S_REJECT")
    elif abs(latest_z) >= 2.0:
        flags.append("1_2S_WARNING")
    if len(z_scores) >= 2 and ((z_scores[-1] > 2.0 and z_scores[-2] > 2.0) or (z_scores[-1] < -2.0 and z_scores[-2] < -2.0)):
        flags.append("2_2S_REJECT")
    return {"mean": round(mean, 4), "sd": round(sd, 4), "z_scores": z_scores, "flags": flags}


def method_comparison_bias(reference: Sequence[float], candidate: Sequence[float]) -> Dict[str, float]:
    pairs = list(zip(reference, candidate))
    if not pairs:
        return {"count": 0.0, "mean_bias": 0.0, "max_abs_bias": 0.0}
    diffs = [c - r for r, c in pairs]
    return {
        "count": float(len(diffs)),
        "mean_bias": round(sum(diffs) / len(diffs), 4),
        "max_abs_bias": round(max(abs(d) for d in diffs), 4),
    }


def measurement_uncertainty(sd: float, coverage_k: float = 2.0) -> Dict[str, float]:
    return {"standard_u": round(sd, 4), "expanded_u": round(abs(sd) * coverage_k, 4), "k": coverage_k}


def audit_cold_chain(temps_c: Iterable[float], min_c: float = 2.0, max_c: float = 8.0) -> Dict[str, object]:
    readings = list(temps_c)
    excursions = [t for t in readings if t < min_c or t > max_c]
    return {"readings": len(readings), "excursions": excursions, "compliant": len(excursions) == 0}


def evaluate_autoverification(
    analyte: str,
    value: float,
    low_ref: float,
    high_ref: float,
    delta_exceeded: bool,
    specimen_rejected: bool,
    qc_ok: bool,
) -> Dict[str, object]:
    holds: List[str] = []
    if specimen_rejected:
        holds.append("SPECIMEN_REJECTED")
    if not qc_ok:
        holds.append("QC_FAILURE")
    if delta_exceeded:
        holds.append("DELTA_CHECK_HOLD")
    if value < low_ref or value > high_ref:
        holds.append("OUT_OF_RANGE_REVIEW")
    return {
        "analyte": analyte,
        "autoverified": not holds,
        "holds": holds,
        "autonomous_clinical_authorization": False,
    }


@dataclass
class CapaTicket:
    ticket_id: str
    category: str
    description: str
    status: str = "OPEN"
    actions: List[str] = field(default_factory=list)

    def close(self) -> bool:
        if not self.actions:
            return False
        self.status = "CLOSED"
        return True
