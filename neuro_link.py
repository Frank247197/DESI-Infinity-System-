
"""DESI Infinity System - Head Neuro-Link Module (v6.2.0).

Computational Neuroscience & Brain-Computer Interface (BCI) Research.
Provides signal filtering, feature extraction, and state classification.
"""
from __future__ import annotations
import logging
import math
from dataclasses import dataclass
from typing import Dict, List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

class NeuroLink:
    def __init__(self) -> None:
        self.name = "HEAD_NEURO-LINK"
        self.version = VERSION

    def _validate_signal(self, signal: List[float]) -> None:
        """Helper to ensure signal is valid for all processing methods."""
        if not signal or not isinstance(signal, (list, tuple)):
            raise ValueError("Signal must be a non-empty list or tuple.")
        if not all(isinstance(x, (int, float)) for x in signal):
            raise TypeError("All signal samples must be numeric.")

    def apply_low_pass_filter(self, signal: List[float], alpha: float = 0.2) -> List[float]:
        """Applies an Exponential Moving Average (EMA) low-pass filter."""
        self._validate_signal(signal)
        if not (0 < alpha <= 1):
            raise ValueError("Alpha must be between 0 and 1.")
            
        filtered = [float(signal[0])]
        for i in range(1, len(signal)):
            new_val = alpha * signal[i] + (1 - alpha) * filtered[-1]
            filtered.append(new_val)
        return filtered

    def extract_time_domain_features(self, signal: List[float]) -> Dict[str, float]:
        """Extracts standard time-domain features (mean, variance, min, max)."""
        self._validate_signal(signal)
        
        n = len(signal)
        mean = sum(signal) / n
        variance = sum((x - mean) ** 2 for x in signal) / n
        
        return {
            "mean": round(mean, 4),
            "variance": round(variance, 4),
            "min": min(signal),
            "max": max(signal)
        }

    def simulate_neural_state_classification(self, signal: List[float]) -> Dict[str, str]:
        """Simulated BCI classification based on variance threshold."""
        features = self.extract_time_domain_features(signal)
        
        if features["variance"] > 1.5:
            return {"state": "ACTIVE", "confidence": "SIMULATED"}
        else:
            return {"state": "RESTING", "confidence": "SIMULATED"}

def self_test() -> bool:
    bci = NeuroLink()
    assert bci.version == VERSION
    
    # 1. Test Filter
    raw_signal = [0.1, 0.8, 0.2, 1.5, 0.3, 2.0, 0.1, 1.8, 0.2, 0.9]
    filtered = bci.apply_low_pass_filter(raw_signal, alpha=0.3)
    assert len(filtered) == 10
    assert filtered[0] == 0.1
    
    # 2. Test Feature Extraction
    features = bci.extract_time_domain_features(raw_signal)
    assert "variance" in features and features["mean"] > 0
    
    # 3. Test Classification (Raw signal has high variance -> ACTIVE)
    classification = bci.simulate_neural_state_classification(raw_signal)
    assert classification["state"] == "ACTIVE"
    
    # 4. Test Error Handling
    try:
        bci.apply_low_pass_filter([], alpha=0.5)
        raise AssertionError("Expected ValueError for empty signal")
    except ValueError:
        pass
        
    try:
        bci.apply_low_pass_filter([1.0, "string"], alpha=0.5)
        raise AssertionError("Expected TypeError for non-numeric signal")
    except TypeError:
        pass

    print("neuro_link: OK")
    return True

if __name__ == "__main__":
    self_test()
