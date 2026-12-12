"""ATLAS Creative Studio - Art Critic AI (v6.2.0).

The ruthless judge. Evaluates the artwork on composition, color theory, 
and adherence to the prompt.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ArtworkAnalysis:
    composition_score: float # 0 to 100
    color_theory_score: float # 0 to 100
    prompt_adherence_score: float # 0 to 100

class ArtCriticAI:
    def evaluate_masterpiece(self, analysis: ArtworkAnalysis) -> str:
        average_score = (analysis.composition_score + analysis.color_theory_score + analysis.prompt_adherence_score) / 3
        
        if average_score < 80.0:
            return f"FAILED: Your artwork scored {average_score:.1f}/100. It lacks the required mastery of art fundamentals."
            
        return f"PASSED: Score {average_score:.1f}/100. You have demonstrated professional artistic skill."

def self_test() -> bool:
    critic = ArtCriticAI()
    
    amateur = ArtworkAnalysis(60.0, 50.0, 70.0)
    assert "FAILED" in critic.evaluate_masterpiece(amateur)
    
    master = ArtworkAnalysis(95.0, 90.0, 85.0)
    assert "PASSED" in critic.evaluate_masterpiece(master)
    print("art_critic_ai: OK")
    return True

if __name__ == "__main__": self_test()
