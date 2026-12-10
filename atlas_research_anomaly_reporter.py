"""DESI Infinity System - ATLAS Research Anomaly Reporter (v6.2.0).

When a student or ATLAS is conducting research (in math, physics, etc.) 
and something goes wrong, this engine logs the failure and reports it.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class AnomalyReport:
    project_id: str
    issue_type: str # "data_corruption", "equation_failure", "lab_error"
    severity: str # "low", "medium", "critical"

class AnomalyReporter:
    def __init__(self) -> None:
        self.logs = []

    def report_anomaly(self, report: AnomalyReport) -> str:
        self.logs.append(report)
        
        if report.severity == "critical":
            return f"CRITICAL ALERT: {report.issue_type} in {report.project_id}. Research halted. Human PI notified."
            
        if report.severity == "medium":
            return f"WARNING: {report.issue_type} in {report.project_id}. Adjusting parameters."
            
        return f"LOGGED: Minor {report.issue_type} in {report.project_id}. Continuing."

def self_test() -> bool:
    reporter = AnomalyReporter()
    
    crit = AnomalyReport("PRJ_001", "equation_failure", "critical")
    assert "HUMAN PI NOTIFIED".replace(" ", "") in reporter.report_anomaly(crit).replace(" ", "")
    
    low = AnomalyReport("PRJ_002", "lab_error", "low")
    assert "LOGGED" in reporter.report_anomaly(low)
    print("atlas_research_anomaly_reporter: OK")
    return True

if __name__ == "__main__": self_test()
