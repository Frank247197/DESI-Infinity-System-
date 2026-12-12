"""ATLAS Arts Lab - Acting Capstone Orchestrator (v6.2.0).

The master controller that runs the virtual acting exam.
"""
from dataclasses import dataclass
from atlas_arts_lab.virtual_theater_environment import VirtualTheater
from atlas_arts_lab.acting_script_generator import ScriptGenerator
from atlas_arts_lab.performance_ai_critic import PerformanceCritic, PerformanceMetrics
from atlas_arts_lab.improvisation_challenge_engine import ImprovEngine
VERSION = "6.2.0"

@dataclass
class ActingSubmission:
    student_id: str
    genre: str
    metrics: PerformanceMetrics

class ActingCapstoneOrchestrator:
    def __init__(self) -> None:
        self.theater = VirtualTheater()
        self.script_gen = ScriptGenerator()
        self.critic = PerformanceCritic()
        self.improv = ImprovEngine()

    def run_exam(self, submission: ActingSubmission) -> str:
        logs = []
        
        # 1. Setup the stage
        stage = self.theater.configure_stage(submission.genre)
        logs.append(f"STAGE SET: {stage.lighting_mood} lighting, Scene: {stage.background_scene}")
        
        # 2. Give script
        script = self.script_gen.generate_script(submission.student_id, submission.genre)
        logs.append(f"SCRIPT ASSIGNED: {script.character_name} ({script.emotional_state})")
        
        # 3. Throw improv challenge
        improv = self.improv.trigger_improvisation()
        logs.append(f"IMPROV CHALLENGE: {improv.prompt}")
        
        # 4. Grade performance
        grade = self.critic.evaluate_performance(submission.metrics)
        logs.append(grade)
        
        return " | ".join(logs)

def self_test() -> bool:
    orchestrator = ActingCapstoneOrchestrator()
    submission = ActingSubmission(
        "Student_99", "drama", 
        PerformanceMetrics(90.0, 85.0, 95.0, 0)
    )
    
    result = orchestrator.run_exam(submission)
    assert "STAGE SET" in result
    assert "SCRIPT ASSIGNED" in result
    assert "IMPROV CHALLENGE" in result
    assert "PASSED" in result
    print("acting_capstone_orchestrator: OK")
    return True

if __name__ == "__main__": self_test()
