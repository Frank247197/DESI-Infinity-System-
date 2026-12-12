"""ATLAS Arts Lab - Performance AI Critic (v6.2.0).

Analyzes the actor's facial expressions, voice, and emotional depth.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class PerformanceMetrics:
    facial_expression_score: float # 0 to 100
    vocal_projection_score: float # 0 to 100
    emotional_authenticity_score: float # 0 to 100
    lines_forgotten: int

class PerformanceCritic:
    def evaluate_performance(self, metrics: PerformanceMetrics) -> str:
        if metrics.lines_forgotten > 3:
            return "FAILED: You forgot your lines too many times. Memorization is mandatory for actors."
            
        average_score = (metrics.facial_expression_score + metrics.vocal_projection_score + metrics.emotional_authenticity_score) / 3.0
        
        if average_score >= 85.0:
            return f"PASSED: Outstanding performance (Score: {average_score:.1f}). You captured the scene perfectly."
            
        return f"FAILED: Average score {average_score:.1f}. Your performance lacked emotional depth and vocal range."

def self_test() -> bool:
    critic = PerformanceCritic()
    
    bad_actor = PerformanceMetrics(40.0, 50.0, 30.0, 5)
    assert "FAILED" in critic.evaluate_performance(bad_actor)
    
    great_actor = PerformanceMetrics(95.0, 90.0, 88.0, 0)
    assert "PASSED" in critic.evaluate_performance(great_actor)
    print("performance_ai_critic: OK")
    return True
