"""DESI Infinity System - Hepatobiliary Surgery Research (v6.2.0)."""
from dataclasses import dataclass

VERSION = "6.2.0"

@dataclass
class LiverResection:
    segments_removed: int
    has_cirrhosis: bool

    def check_resectability(self) -> str:
        # Need at least 2-3 future liver remnant segments (out of 8)
        remnant = 8 - self.segments_removed
        if self.has_cirrhosis and remnant < 5:
            return "CONTRAINDICATED: Cirrhotic liver requires larger remnant."
        if remnant < 2:
            return "CONTRAINDICATED: Insufficient future liver remnant."
        return "APPROVED: Safe for resection."

def self_test() -> bool:
    assert "CONTRAINDICATED" in LiverResection(7, False).check_resectability()
    assert "APPROVED" in LiverResection(4, False).check_resectability()
    print("hepatobiliary_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
