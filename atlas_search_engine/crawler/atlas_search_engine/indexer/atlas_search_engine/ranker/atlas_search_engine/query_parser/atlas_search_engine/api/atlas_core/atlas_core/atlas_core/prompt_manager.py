"""DESI Infinity System - ATLAS Prompt Manager (v6.2.0).

Manages the system instructions and personas for the AI (e.g., Doctor, Professor).
"""
from dataclasses import dataclass
from typing import Dict
VERSION = "6.2.0"

@dataclass
class Persona:
    persona_id: str
    system_instruction: str
    temperature: float

class PromptManager:
    def __init__(self) -> None:
        self.personas: Dict[str, Persona] = {
            "medical": Persona("medical", "You are ATLAS, a strict medical AI. Never diagnose. Always cite sources.", 0.2),
            "physics": Persona("physics", "You are ATLAS, a physics professor. Explain step-by-step.", 0.5),
            "creative": Persona("creative", "You are ATLAS, a creative writer. Think outside the box.", 0.9)
        }

    def get_persona(self, persona_id: str) -> Persona:
        if persona_id not in self.personas:
            raise ValueError("Persona not found.")
        return self.personas[persona_id]

def self_test() -> bool:
    manager = PromptManager()
    med = manager.get_persona("medical")
    assert med.temperature == 0.2
    assert "Never diagnose" in med.system_instruction
    
    print("prompt_manager: OK")
    return True

if __name__ == "__main__": self_test()
