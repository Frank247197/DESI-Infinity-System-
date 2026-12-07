"""DESI Infinity System - Cardiac Imaging Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class EchoResults:
    ejection_fraction: float
    wall_motion_abnormality: bool
    valve_stenosis_gradient_mmhg: float

class CardiacImagingAnalyzer:
    def analyze_echo(self, echo: EchoResults) -> str:
        if echo.ejection_fraction < 0 or echo.ejection_fraction > 100:
            raise ValueError("EF out of bounds")
            
        findings = []
        if echo.ejection_fraction < 40.0:
            findings.append("Reduced LVEF")
        if echo.wall_motion_abnormality:
            findings.append("Regional Wall Motion Abnormality (RMWA) - indicates prior ischemia")
        if echo.valve_stenosis_gradient_mmhg > 40.0:
            findings.append("Severe Valve Stenosis (Gradient > 40 mmHg)")
            
        if not findings:
            return "NORMAL: Echo shows no major abnormalities."
        return "ABNORMAL: " + " | ".join(findings)

def self_test() -> bool:
    analyzer = CardiacImagingAnalyzer()
    
    normal = EchoResults(60.0, False, 10.0)
    assert "NORMAL" in analyzer.analyze_echo(normal)
    
    abnormal = EchoResults(30.0, True, 50.0)
    result = analyzer.analyze_echo(abnormal)
    assert "Reduced LVEF" in result and "Severe Valve Stenosis" in result
    print("cardiac_imaging_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
