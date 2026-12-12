"""ATLAS Arts Lab - Improvisation Challenge Engine (v6.2.0).

Throws unexpected twists at the actor to test their live adaptability.
"""
from dataclasses import dataclass
import random
VERSION = "6.2.0"

@dataclass
class ImprovChallenge:
    prompt: str
    time_to_react_seconds: int

class ImprovEngine:
    def trigger_improvisation(self) -> ImprovChallenge:
        twists = [
            "The building alarm just went off. You must react without breaking character.",
            "The other actor just forgot their lines. Ad-lib to save the scene.",
            "You just realized the person you are talking to is a ghost.",
            "A prop falls over loudly. Incorporate it into your scene."
        ]
        
        return ImprovChallenge(random.choice(twists), time_to_react_seconds=3)

def self_test() -> bool:
    engine = ImprovEngine()
    challenge = engine.trigger_improvisation()
    
    assert challenge.time_to_react_seconds == 3
    assert len(challenge.prompt) > 20
    print("improvisation_challenge_engine: OK")
    return True
