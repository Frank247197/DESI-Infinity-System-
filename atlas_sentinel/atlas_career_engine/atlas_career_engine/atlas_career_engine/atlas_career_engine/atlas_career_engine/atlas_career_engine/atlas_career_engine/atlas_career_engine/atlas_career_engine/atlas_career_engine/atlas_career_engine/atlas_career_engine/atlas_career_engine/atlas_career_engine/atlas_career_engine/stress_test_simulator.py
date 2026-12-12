"""ATLAS Career - Stress Test Simulator (v6.2.0).

Throws unexpected system failures during the test to see how the 
candidate handles extreme pressure and chaos.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class TestEnvironment:
    time_left_seconds: int
    errors_injected: int = 0

class StressSimulator:
    def inject_crisis(self, env: TestEnvironment, time_left: int) -> str:
        if time_left < 60:
            return "WARNING: Do not inject errors when time is almost up."
            
        env.errors_injected += 1
        return f"CRISIS INJECTED #{env.errors_injected}: Database just crashed. You have {time_left//2} seconds to fix it and finish."

def self_test() -> bool:
    sim = StressSimulator()
    env = TestEnvironment(300)
    assert "CRISIS INJECTED" in sim.inject_crisis(env, 200)
    assert "WARNING" in sim.inject_crisis(env, 30)
    print("stress_test_simulator: OK")
    return True

if __name__ == "__main__": self_test()
