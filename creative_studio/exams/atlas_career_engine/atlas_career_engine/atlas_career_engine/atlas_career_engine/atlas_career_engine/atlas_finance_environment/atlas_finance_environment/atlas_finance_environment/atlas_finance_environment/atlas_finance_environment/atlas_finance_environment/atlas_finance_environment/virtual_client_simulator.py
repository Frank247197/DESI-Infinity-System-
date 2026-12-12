"""ATLAS Finance Lab - Virtual Client Simulator (v6.2.0).

Roleplays a real human client. Tests the student's communication and empathy.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ClientMessage:
    client_name: str
    mood: str # "calm", "panicked", "angry"
    portfolio_drop_pct: float

class VirtualClient:
    def generate_client_reaction(self, msg: ClientMessage) -> str:
        if msg.mood == "panicked" and msg.portfolio_drop_pct > 10.0:
            return f"CLIENT ({msg.client_name}): 'I am losing my life savings! Sell everything right now before we go broke!'"
            
        if msg.mood == "angry" and msg.portfolio_drop_pct > 5.0:
            return f"CLIENT ({msg.client_name}): 'I hired you to make me money, not lose it. Explain yourself!'"
            
        return f"CLIENT ({msg.client_name}): 'I trust your strategy. What is our next move?'"

def self_test() -> bool:
    client = VirtualClient()
    
    panic = ClientMessage("John", "panicked", 15.0)
    assert "losing my life savings" in client.generate_client_reaction(panic)
    
    calm = ClientMessage("Mary", "calm", 0.0)
    assert "trust your strategy" in client.generate_client_reaction(calm)
    print("virtual_client_simulator: OK")
    return True

if __name__ == "__main__": self_test()
