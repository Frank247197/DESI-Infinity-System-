"""DESI∞ INFINITY SYSTEM V6.2.0 — qPCR/NGS batch contamination & run-QC checks."""

from typing import Dict, Sequence


def evaluate_qpcr_run(
    run_id: str,
    target_ct: float,
    positive_ctrl_ct: float,
    ntc_undetermined: bool,
    max_ctrl_ct: float = 32.0,
) -> Dict[str, object]:
    contamination = not ntc_undetermined
    ctrl_ok = positive_ctrl_ct <= max_ctrl_ct
    valid_run = ctrl_ok and not contamination
    return {
        "run_id": run_id,
        "target_ct": target_ct,
        "contamination_flag": contamination,
        "valid_run": valid_run,
        "clinical_use": "PROHIBITED_SIMULATION_ONLY",
    }


def summarize_coverage(depths: Sequence[float], min_depth: float = 30.0) -> Dict[str, object]:
    if not depths:
        return {"mean_depth": 0.0, "pass_ratio": 0.0}
    passing = sum(1 for d in depths if d >= min_depth)
    return {
        "mean_depth": round(sum(depths) / len(depths), 2),
        "pass_ratio": round(passing / len(depths), 4),
    }
