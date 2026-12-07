"""DESI Infinity System - Plastic Surgery Knowledge (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict

VERSION = "6.2.0"

@dataclass
class FlapType:
    name: str
    blood_supply_type: str # Axial, Random, Perforator

class PlasticSurgeryKnowledge:
    def __init__(self) -> None:
        self._flaps: Dict[str, FlapType] = {}

    def add_flap(self, flap: FlapType) -> None:
        self._flaps[flap.name.lower()] = flap

    def get_by_blood_supply(self, supply: str) -> list[FlapType]:
        return [f for f in self._flaps.values() if f.blood_supply_type.lower() == supply.lower()]

def self_test() -> bool:
    knowledge = PlasticSurgeryKnowledge()
    knowledge.add_flap(FlapType("DIEP", "Perforator"))
    knowledge.add_flap(FlapType("TRAM", "Axial"))
    assert len(knowledge.get_by_blood_supply("Perforator")) == 1
    print("plastic_surgery_knowledge: OK")
    return True

if __name__ == "__main__": self_test()
