"""DESI Infinity System - Prostate Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ProstateProfile:
    psa_level: float
    gleason_score: int # 6 to 10

    def surgical_indication(self) -> str:
        if self.gleason_score >= 8 or self.psa_level > 20.0:
            return "SURGERY: High-risk prostate cancer. Radical Prostatectomy + node dissection."
        if self.gleason_score >= 7:
            return "OPTIONS: Active surveillance, radiation, or Robotic Prostatectomy."
        return "CONSERVATIVE: Low risk. Active surveillance preferred."

def self_test() -> bool:
    assert "High-risk" in ProstateProfile(25.0, 8).surgical_indication()
    assert "Active surveillance" in ProstateProfile(5.0, 6).surgical_indication()
    print("prostate_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
