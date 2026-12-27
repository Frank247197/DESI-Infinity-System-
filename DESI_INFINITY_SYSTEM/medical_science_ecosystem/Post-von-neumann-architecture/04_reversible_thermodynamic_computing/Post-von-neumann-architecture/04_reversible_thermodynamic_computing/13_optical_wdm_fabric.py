"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Wavelength-division multiplexing (WDM) interconnect bandwidth calculator.
"""

from typing import Dict


def wdm_fabric_bandwidth_tbps(lambdas: int, gbps_per_lambda: float = 200.0) -> Dict[str, object]:
    tbps = (max(0, lambdas) * max(0.0, gbps_per_lambda)) / 1000.0
    return {"lambdas": lambdas, "gbps_per_lambda": gbps_per_lambda, "aggregate_tbps": round(tbps, 3)}
