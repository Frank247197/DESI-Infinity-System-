"""DESI Infinity System - Bone Anatomy Database (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict

VERSION = "6.2.0"

@dataclass
class LongBone:
    name: str
    healing_time_weeks: int

class BoneAnatomyDB:
    def __init__(self) -> None:
        self._bones: Dict[str, LongBone] = {}

    def add_bone(self, bone: LongBone) -> None:
        self._bones[bone.name.lower()] = bone

    def get_healing_time(self, bone_name: str) -> int:
        name = bone_name.lower()
        if name not in self._bones:
            raise ValueError(f"Bone {bone_name} not found.")
        return self._bones[name].healing_time_weeks

def self_test() -> bool:
    db = BoneAnatomyDB()
    db.add_bone(LongBone("Femur", 12))
    db.add_bone(LongBone("Radius", 6))
    assert db.get_healing_time("Femur") == 12
    assert db.get_healing_time("radius") == 6
    print("bone_anatomy_database: OK")
    return True

if __name__ == "__main__": self_test()
