"""DESI Infinity System - Neurosurgical Imaging Analyzer (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class NeuroImageScan:
    scan_id: str
    midline_shift_mm: float
    ventricular_compression: bool
    edema_volume_cc: float

class NeuroImagingAnalyzer:
    def assess_herniation_risk(self, scan: NeuroImageScan) -> str:
        if scan.midline_shift_mm < 0:
            raise ValueError("Midline shift cannot be negative")
            
        if scan.midline_shift_mm > 5.0 and scan.ventricular_compression:
            return "CRITICAL: High risk of brain herniation. Emergency decompressive craniectomy indicated."
        elif scan.midline_shift_mm > 5.0:
            return "WARNING: Significant midline shift. Administer mannitol/hypertonic saline."
        elif scan.midline_shift_mm > 2.0:
            return "CAUTION: Mild shift detected. Monitor ICP closely."
        return "STABLE: No significant mass effect."

def self_test() -> bool:
    analyzer = NeuroImagingAnalyzer()
    
    stable = NeuroImageScan("S1", 0.5, False, 10.0)
    assert "STABLE" in analyzer.assess_herniation_risk(stable)
    
    critical = NeuroImageScan("S2", 8.0, True, 80.0)
    assert "CRITICAL" in analyzer.assess_herniation_risk(critical)
    print("neurosurgical_imaging_analyzer: OK")
    return True

if __name__ == "__main__":
    self_test()
