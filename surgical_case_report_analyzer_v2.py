"""DESI Infinity System - Surgical Case Report Analyzer V2 (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class CaseReport:
    title: str
    complication: str
    is_fatal: bool

    def extract_lesson(self) -> str:
        if self.is_fatal:
            return f"CRITICAL LESSON: Fatal complication ({self.complication}). Review safety protocols."
        return f"CLINICAL LESSON: Managed complication ({self.complication})."

def self_test() -> bool:
    assert "CRITICAL" in CaseReport("Aortic injury", "Hemorrhage", True).extract_lesson()
    assert "CLINICAL" in CaseReport("Infection", "Wound dehiscence", False).extract_lesson()
    print("surgical_case_report_analyzer_v2: OK")
    return True

if __name__ == "__main__": self_test()
