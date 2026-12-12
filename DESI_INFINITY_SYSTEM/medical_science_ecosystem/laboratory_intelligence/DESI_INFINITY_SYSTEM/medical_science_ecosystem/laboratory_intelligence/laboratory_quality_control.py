import math


class LaboratoryQualityControl:
    def __init__(self):
        self.version = "V6.2.0"

    def westgard_check(self, values: list[float], mean: float, sd: float) -> dict[str, object]:
        if sd <= 0 or not values:
            return {"version": self.version, "valid": False, "reason": "Positive SD and non-empty values required."}
        z_scores = [(v - mean) / sd for v in values]
        violations: list[str] = []
        if abs(z_scores[-1]) > 3.0:
            violations.append("1_3s_rejection")
        elif abs(z_scores[-1]) > 2.0:
            violations.append("1_2s_warning")
        if len(z_scores) >= 2 and all(z > 2.0 for z in z_scores[-2:]) or all(z < -2.0 for z in z_scores[-2:]):
            violations.append("2_2s_rejection")
        if len(z_scores) >= 4 and all(z > 1.0 for z in z_scores[-4:]) or all(z < -1.0 for z in z_scores[-4:]):
            violations.append("4_1s_rejection")
        if len(z_scores) >= 10 and all(z > 0.0 for z in z_scores[-10:]) or all(z < 0.0 for z in z_scores[-10:]):
            violations.append("10x_rejection")
        rejected = any(v.endswith("_rejection") for v in violations)
        return {
            "version": self.version,
            "valid": True,
            "run_status": "REJECT" if rejected else ("WARN" if violations else "ACCEPT"),
            "violations": violations,
            "latest_z": round(z_scores[-1], 3),
            "cv_percent": round((sd / mean) * 100.0, 2) if mean != 0 else math.nan,
        }
