"""ATLAS Biomedical Lab - ECG Signal Analyzer (v6.2.0)."""
from typing import List
VERSION = "6.2.0"

class ECGAnalyzer:
    @staticmethod
    def calculate_heart_rate(rr_intervals_ms: List[float]) -> float:
        if not rr_intervals_ms:
            return 0.0
        avg_rr = sum(rr_intervals_ms) / len(rr_intervals_ms)
        # HR = 60,000 ms / avg RR interval
        return round(60000.0 / avg_rr, 1)

def self_test() -> bool:
    # 800ms between beats = 75 BPM
    assert ECGAnalyzer.calculate_heart_rate([800.0, 800.0, 800.0]) == 75.0
    print("ecg_signal_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
