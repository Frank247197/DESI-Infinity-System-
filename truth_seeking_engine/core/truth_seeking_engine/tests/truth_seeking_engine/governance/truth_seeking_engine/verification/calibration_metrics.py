"""DESI∞ INFINITY SYSTEM V6.2.0 — Brier score & abstention-rate evaluator."""

from typing import Dict, Sequence, Tuple


def compute_calibration_summary(pairs: Sequence[Tuple[float, int]]) -> Dict[str, float]:
    if not pairs:
        return {"count": 0.0, "brier_score": 0.0, "mean_confidence": 0.0}
    n = float(len(pairs))
    brier = sum((max(0.0, min(1.0, p)) - y) ** 2 for p, y in pairs) / n
    mean_conf = sum(max(0.0, min(1.0, p)) for p, _ in pairs) / n
    return {"count": n, "brier_score": round(brier, 5), "mean_confidence": round(mean_conf, 5)}
