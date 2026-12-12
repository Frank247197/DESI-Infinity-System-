"""ATLAS Career - Practical Sandbox (v6.2.0).

A live simulation where ATLAS watches the candidate do the actual job.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SandboxTask:
    task_name: str
    time_taken_minutes: float
    has_errors: bool

class PracticalSandbox:
    def evaluate_task(self, task: SandboxTask) -> str:
        if task.has_errors:
            return "FAILED: Task had critical errors."
        if task.time_taken_minutes > 60.0:
            return "FAILED: Task took too long (Over 1 hour)."
            
        return "PASSED: Task completed perfectly within the time limit."

def self_test() -> bool:
    sandbox = PracticalSandbox()
    task = SandboxTask("Fix the broken Python script", 25.0, False)
    assert "PASSED" in sandbox.evaluate_task(task)
    print("practical_sandbox: OK")
    return True
