"""ATLAS Neuroscience Lab - EEG Frequency Analyzer (v6.2.0)."""
VERSION = "6.2.0"

class EEGAnalyzer:
    @staticmethod
    def classify_brainwave(frequency_hz: float) -> str:
        if 0.5 <= frequency_hz <= 4.0: return "Delta (Deep Sleep)"
        if 4.0 < frequency_hz <= 8.0: return "Theta (Drowsy)"
        if 8.0 < frequency_hz <= 13.0: return "Alpha (Relaxed)"
        if 13.0 < frequency_hz <= 30.0: return "Beta (Active)"
        if frequency_hz > 30.0: return "Gamma (High Cognition)"
        return "Unknown"

def self_test() -> bool:
    assert "Alpha" in EEGAnalyzer.classify_brainwave(10.0)
    assert "Delta" in EEGAnalyzer.classify_brainwave(2.0)
    print("eeg_frequency_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
