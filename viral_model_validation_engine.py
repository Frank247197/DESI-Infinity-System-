"""DESI Infinity System - Viral Model Validation Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import List, Dict

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ValidationCheck:
    check_id: str
    model_name: str
    metric: str
    predicted: float
    observed: float
    acceptable_error_pct: float = 10.0

    def __post_init__(self) -> None:
        if not self.check_id or not self.model_name:
            raise ValueError("IDs required")
        if self.acceptable_error_pct <= 0:
            raise ValueError("Error tolerance must be > 0")

class ModelValidationEngine:
    def __init__(self) -> None:
        self._checks: Dict[str, ValidationCheck] = {}

    def add(self, check: ValidationCheck) -> None:
        if check.check_id in self._checks:
            raise ValueError(f"duplicate check_id: {check.check_id}")
        self._checks[check.check_id] = check

    def calculate_error_pct(self, check_id: str) -> float:
        c = self._checks[check_id]
        if c.observed == 0:
            return float('inf') if c.predicted != 0 else 0.0
        return round(abs(c.predicted - c.observed) / abs(c.observed) * 100, 2)

    def is_valid(self, check_id: str) -> bool:
        return self.calculate_error_pct(check_id) <= self._checks[check_id].acceptable_error_pct

    def validation_summary(self) -> Dict[str, int]:
        passed = sum(1 for cid in self._checks if self.is_valid(cid))
        return {"total": len(self._checks), "passed": passed, "failed": len(self._checks) - passed}

def self_test() -> bool:
    engine = ModelValidationEngine()
    engine.add(ValidationCheck("V1", "SIR_Model", "Peak Infected", 15000, 14800, 5.0))
    engine.add(ValidationCheck("V2", "SIR_Model", "Total Deaths", 5000, 3500, 10.0))
    
    assert engine.calculate_error_pct("V1") == 1.35
    assert engine.is_valid("V1") is True
    assert engine.is_valid("V2") is False # Error > 10%
    assert engine.validation_summary()["passed"] == 1
    print("viral_model_validation_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
