"""ATLAS CS Lab - Prompt Engine (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Prompt:
    system_instruction: str
    user_input: str
    temperature: float = 0.7

class PromptEngine:
    def build_prompt(self, prompt: Prompt) -> dict:
        if prompt.temperature < 0.0 or prompt.temperature > 2.0:
            return {"error": "Temperature must be between 0.0 and 2.0"}
            
        return {
            "model": "gpt-4",
            "messages": [
                {"role": "system", "content": prompt.system_instruction},
                {"role": "user", "content": prompt.user_input}
            ],
            "temperature": prompt.temperature
        }

def self_test() -> bool:
    engine = PromptEngine()
    p = Prompt("You are a helpful physics tutor.", "Explain gravity.")
    payload = engine.build_prompt(p)
    
    assert payload["messages"][0]["role"] == "system"
    assert "gravity" in payload["messages"][1]["content"].lower()
    print("prompt_engine: OK")
    return True

if __name__ == "__main__": self_test()
