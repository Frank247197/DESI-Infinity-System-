"""DESI Infinity System - ATLAS Model Router (v6.2.0).

Routes AI queries to the best model (OpenAI, Anthropic, Local) based on 
the task and system availability.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class AIModel:
    provider: str
    name: str
    cost_per_1k_tokens: float
    is_available: bool = True

class ModelRouter:
    def __init__(self) -> None:
        self.models: List[AIModel] = [
            AIModel("OpenAI", "gpt-4", 0.03),
            AIModel("Anthropic", "claude-3-opus", 0.025),
            AIModel("Local", "llama-3-70b", 0.0) # Free local compute
        ]

    def select_model(self, requires_high_reasoning: bool) -> str:
        if not requires_high_reasoning:
            # Route simple tasks to the free local model to save money
            local = next(m for m in self.models if m.provider == "Local")
            if local.is_available:
                return local.name
                
        # For complex tasks, choose the cheapest available high-reasoning model
        available_models = [m for m in self.models if m.is_available and m.cost_per_1k_tokens > 0]
        if not available_models:
            return "No external models available."
            
        best_model = min(available_models, key=lambda m: m.cost_per_1k_tokens)
        return best_model.name

def self_test() -> bool:
    router = ModelRouter()
    
    # Simple task goes to free local model
    assert router.select_model(False) == "llama-3-70b"
    
    # Complex task goes to cheapest paid model (Anthropic)
    assert router.select_model(True) == "claude-3-opus"
    
    print("model_router: OK")
    return True

if __name__ == "__main__": self_test()
