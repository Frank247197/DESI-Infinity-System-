"""DESI Infinity System - DESI Surgical Neural Interface (v6.2.0).

Connects the BCI (neuro_link.py) to the Surgical Robotics Core.
This allows a surgeon's neural signals to command the robot safely.
"""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Dict

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class NeuralCommand:
    command_id: str
    action: str # e.g., "move_left", "grasp", "stop"
    confidence: float

class SurgicalNeuralInterface:
    def __init__(self) -> None:
        self._command_map: Dict[str, str] = {
            "move_left": "J1:10.0",
            "move_right": "J1:-10.0",
            "stop": "STOP_ALL"
        }

    def process_brain_signal(self, command: NeuralCommand) -> str:
        """Translates a high-confidence brain signal into a robotic command."""
        if not (0.0 <= command.confidence <= 1.0):
            raise ValueError("Confidence must be 0.0 to 1.0")
            
        # Safety threshold: Surgeon must be >80% confident to move the robot
        if command.confidence < 0.80:
            return "IGNORED: Low neural confidence"
            
        if command.action not in self._command_map:
            return "IGNORED: Unknown neural action"
            
        return self._command_map[command.action]

def self_test() -> bool:
    interface = SurgicalNeuralInterface()
    
    # High confidence command
    cmd1 = NeuralCommand("NC1", "move_left", 0.95)
    assert interface.process_brain_signal(cmd1) == "J1:10.0"
    
    # Low confidence command (must be ignored for safety)
    cmd2 = NeuralCommand("NC2", "move_right", 0.60)
    assert "IGNORED" in interface.process_brain_signal(cmd2)
    
    # Emergency stop
    cmd3 = NeuralCommand("NC3", "stop", 0.99)
    assert interface.process_brain_signal(cmd3) == "STOP_ALL"
    
    print("desi_surgical_neural_interface: OK")
    return True

if __name__ == "__main__":
    self_test()
