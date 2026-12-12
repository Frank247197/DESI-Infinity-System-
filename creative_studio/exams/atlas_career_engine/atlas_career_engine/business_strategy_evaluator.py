"""ATLAS Career - Business Strategy Evaluator (v6.2.0).

Grades the student's written business plan and risk analysis.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class BusinessPlan:
    candidate_id: str
    executive_summary: str
    risk_analysis: str
    financial_projections: str

class StrategyEvaluator:
    def evaluate_plan(self, plan: BusinessPlan) -> str:
        if len(plan.executive_summary) < 100:
            return "FAILED: Executive summary is too brief. A CEO must communicate clearly."
            
        if "risk" not in plan.risk_analysis.lower():
            return "FAILED: You failed to identify any risks. In business, ignoring risk leads to bankruptcy."
            
        if "$" not in plan.financial_projections:
            return "FAILED: Financial projections lack actual numbers ($)."
            
        return f"PASSED: Strategy for {plan.candidate_id} is robust and financially sound."

def self_test() -> bool:
    evaluator = StrategyEvaluator()
    
    bad_plan = BusinessPlan("C1", "We will sell stuff.", "No risks.", "Make money.")
    assert "FAILED" in evaluator.evaluate_plan(bad_plan)
    
    good_plan = BusinessPlan("C2", "Our company will build AI software for hospitals." + " word"*20, "Main risk is regulatory approval.", "Projected revenue: $5,000,000.")
    assert "PASSED" in evaluator.evaluate_plan(good_plan)
    print("business_strategy_evaluator: OK")
    return True

if __name__ == "__main__": self_test()
