"""DESI Infinity System - ATLAS Automated Testing Suite (v6.2.0).

This is the core logic that tells ATLAS how to test the board.
It compares the physical telemetry to the student's digital blueprint.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ExpectedResult:
    test_name: str
    expected_voltage: float
    actual_voltage: float

class AutomatedTestingSuite:
    def evaluate_test(self, result: ExpectedResult) -> str:
        tolerance = 0.2 # Allow 0.2V of error
        
        diff = abs(result.expected_voltage - result.actual_voltage)
        
        if diff <= tolerance:
            return f"[PASS] {result.test_name}: Voltage matched ({result.actual_voltage}V)."
        else:
            return f"[FAIL] {result.test_name}: Expected {result.expected_voltage}V but got {result.actual_voltage}V. Check your resistors."

def self_test() -> bool:
    suite = AutomatedTestingSuite()
    
    pass_test = ExpectedResult("Power Rail", 5.0, 5.1)
    assert "[PASS]" in suite.evaluate_test(pass_test)
    
    fail_test = ExpectedResult("Power Rail", 5.0, 3.3)
    assert "[FAIL]" in suite.evaluate_test(fail_test)
    
    print("atlas_automated_testing_suite: OK")
    return True

if __name__ == "__main__": self_test()
