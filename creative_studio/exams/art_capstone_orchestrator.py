"""ATLAS Creative Studio - Art Capstone Orchestrator (v6.2.0).

The master controller that runs the Art Exam.
"""
from dataclasses import dataclass
from creative_studio.exams.studio_exam_lockdown import StudioLockdown, StudioSession
from creative_studio.exams.art_originality_detector import ArtOriginalityDetector, ArtSubmission
from creative_studio.exams.art_critic_ai import ArtCriticAI, ArtworkAnalysis
from creative_studio.exams.art_prompt_generator import ArtPromptGenerator
VERSION = "6.2.0"

@dataclass
class ArtExamSubmission:
    student_id: str
    image_hash: str
    metadata: dict
    analysis_scores: ArtworkAnalysis

class ArtCapstoneOrchestrator:
    def __init__(self) -> None:
        self.lockdown = StudioLockdown()
        self.detector = ArtOriginalityDetector()
        self.critic = ArtCriticAI()
        self.prompt_gen = ArtPromptGenerator()

    def run_exam(self, submission: ArtExamSubmission) -> str:
        session = StudioSession(submission.student_id)
        
        # 1. Enforce lockdown
        self.lockdown.start_exam_lockdown(session)
        
        # 2. Check originality
        art = ArtSubmission(submission.student_id, submission.image_hash, submission.metadata)
        original_check = self.detector.verify_originality(art)
        if "FAILED" in original_check:
            return original_check
            
        # 3. Grade the art
        return self.critic.evaluate_masterpiece(submission.analysis_scores)

def self_test() -> bool:
    orchestrator = ArtCapstoneOrchestrator()
    
    # Good artwork
    good_submission = ArtExamSubmission(
        "S1", "NEW_HASH_123", {"software": "ATLAS Studio"}, 
        ArtworkAnalysis(90.0, 85.0, 95.0)
    )
    assert "PASSED" in orchestrator.run_exam(good_submission)
    
    # Stolen artwork
    bad_submission = ArtExamSubmission(
        "S2", "HASH_MONA_LISA", {}, 
        ArtworkAnalysis(100.0, 100.0, 100.0)
    )
    assert "FAILED: This image matches" in orchestrator.run_exam(bad_submission)
    
    print("art_capstone_orchestrator: OK")
    return True

if __name__ == "__main__": self_test()
