"""DESI Infinity System - Viral Uncertainty Estimator (v6.2.0)."""
from __future__ import annotations
import logging
import math
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class UncertaintyEstimate:
    metric_name: str
    point_estimate: float
    standard_error: float
    confidence_interval_95: tuple[float, float]

class UncertaintyEstimator:
    @staticmethod
    def from_samples(metric_name: str, samples: list[float]) -> UncertaintyEstimate:
        if len(samples) < 2:
            raise ValueError("Need at least 2 samples to estimate uncertainty")
            
        n = len(samples)
        mean = sum(samples) / n
        variance = sum((x - mean) ** 2 for x in samples) / (n - 1)
        std_dev = math.sqrt(variance)
        standard_error = std_dev / math.sqrt(n)
        
        # 95% CI approx: mean +/- 1.96 * SE
        margin = 1.96 * standard_error
        return UncertaintyEstimate(
            metric_name=metric_name,
            point_estimate=round(mean, 4),
            standard_error=round(standard_error, 4),
            confidence_interval_95=(round(mean - margin, 4), round(mean + margin, 4))
        )

def self_test() -> bool:
    samples = [3.1, 3.5, 2.9, 3.3, 3.0] # R0 estimates
    est = UncertaintyEstimator.from_samples("R0", samples)
    
    assert est.point_estimate == 3.16
    assert est.standard_error > 0
    assert est.confidence_interval_95[0] < est.point_estimate < est.confidence_interval_95[1]
    print("viral_uncertainty_estimator: OK")
    return True

if __name__ == "__main__":
    self_test()
