"""DESI∞ INFINITY SYSTEM V6.2.0 — Checks reportable analytical measurement range."""

from typing import Dict


def check_amr(value: float, lower_limit: float, upper_limit: float) -> Dict[str, object]:
    if value < lower_limit:
        state = "BELOW_AMR"
    elif value > upper_limit:
        state = "ABOVE_AMR"
    else:
        state = "WITHIN_AMR"
    return {"value": value, "lower": lower_limit, "upper": upper_limit, "state": state}
