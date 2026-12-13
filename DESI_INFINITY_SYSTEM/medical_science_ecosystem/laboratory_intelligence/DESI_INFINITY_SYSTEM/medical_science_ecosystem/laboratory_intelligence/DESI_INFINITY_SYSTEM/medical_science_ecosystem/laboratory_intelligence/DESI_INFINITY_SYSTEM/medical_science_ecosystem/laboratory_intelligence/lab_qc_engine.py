import math


class LabQCEngine:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def compute_stats(self, values: list[float]) -> dict[str, object]:
        n = len(values)
        if n == 0:
            return {
                "system": self.system_name,
                "intelligence": self.intelligence,
                "version": self.version,
                "count": 0,
                "mean": 0.0,
                "sd": 0.0,
                "cv_percent": 0.0,
            }
        mean_val = sum(values) / n
        variance = sum((x - mean_val) ** 2 for x in values) / (n - 1 if n > 1 else 1)
        sd_val = math.sqrt(variance) if n > 1 else 0.0
        cv_percent = (sd_val / mean_val * 100.0) if mean_val != 0 else 0.0
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "count": n,
            "mean": round(mean_val, 6),
            "sd": round(sd_val, 6),
            "cv_percent": round(cv_percent, 4),
        }

    def westgard_check(self, value: float, mean: float, sd: float) -> dict[str, object]:
        z_score = abs(value - mean) / sd if sd > 0 else 0.0
        rule_flag = "pass"
        if z_score > 3.0:
            rule_flag = "reject_1_3s"
        elif z_score > 2.0:
            rule_flag = "warning_1_2s"
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "value": value,
            "mean": mean,
            "sd": sd,
            "z_score": round(z_score, 4),
            "status": rule_flag,
        }
