"""ATLAS Medical Lab - Clinical Trial Analyzer (v6.2.0)."""
VERSION = "6.2.0"

class ClinicalTrialAnalyzer:
    @staticmethod
    def calculate_relative_risk_ratio(events_treatment: int, total_treatment: int, events_control: int, total_control: int) -> float:
        if total_treatment == 0 or total_control == 0: return 0.0
        
        risk_treatment = events_treatment / total_treatment
        risk_control = events_control / total_control
        
        if risk_control == 0:
            return float('inf') if risk_treatment > 0 else 1.0
            
        return round(risk_treatment / risk_control, 4)

def self_test() -> bool:
    # Treatment: 10/100 events. Control: 20/100 events. RR = 0.5
    assert ClinicalTrialAnalyzer.calculate_relative_risk_ratio(10, 100, 20, 100) == 0.5
    print("clinical_trial_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
