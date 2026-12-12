"""ATLAS Sentinel - Threat Detection Engine (v6.2.0).

Analyzes voice and text for credible threats against the user.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ThreatAnalysis:
    text_input: str
    threat_level: str # "safe", "warning", "critical"
    triggers: list[str]

class ThreatDetectionEngine:
    def __init__(self) -> None:
        self.critical_keywords = ["kill you", "gun", "murder", "bomb"]
        self.warning_keywords = ["hit you", "attack", "hurt"]

    def analyze_threat(self, text: str) -> ThreatAnalysis:
        text_lower = text.lower()
        triggers = []
        
        for kw in self.critical_keywords:
            if kw in text_lower:
                triggers.append(kw)
                
        if triggers:
            return ThreatAnalysis(text, "critical", triggers)
            
        for kw in self.warning_keywords:
            if kw in text_lower:
                triggers.append(kw)
                
        if triggers:
            return ThreatAnalysis(text, "warning", triggers)
            
        return ThreatAnalysis(text, "safe", [])

def self_test() -> bool:
    engine = ThreatDetectionEngine()
    
    critical = engine.analyze_threat("I am going to kill you tonight.")
    assert critical.threat_level == "critical"
    assert "kill you" in critical.triggers
    
    safe = engine.analyze_threat("I love studying physics with ATLAS.")
    assert safe.threat_level == "safe"
    print("threat_detection_engine: OK")
    return True

if __name__ == "__main__": self_test()
