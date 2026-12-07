"""DESI Infinity System - Surgical Sterile Field Manager (v6.2.0).

Infection is the enemy. This engine tracks the sterile field and 
immediately flags if a non-sterile object breaches the boundary.
"""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import Set

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

class SterileFieldManager:
    def __init__(self) -> None:
        self._sterile_items: Set[str] = set()
        self._contaminated_items: Set[str] = set()

    def sterilize_item(self, item_id: str) -> None:
        self._contaminated_items.discard(item_id)
        self._sterile_items.add(item_id)

    def contaminate_item(self, item_id: str) -> None:
        if item_id in self._sterile_items:
            self._sterile_items.remove(item_id)
        self._contaminated_items.add(item_id)

    def check_breach(self, item_id: str) -> str:
        if item_id in self._contaminated_items:
            return f"CRITICAL BREACH: {item_id} is contaminated! Remove from field immediately."
        if item_id not in self._sterile_items:
            return f"WARNING: {item_id} sterility status unknown."
        return f"SAFE: {item_id} is sterile."

def self_test() -> bool:
    manager = SterileFieldManager()
    manager.sterilize_item("Scalpel_01")
    manager.sterilize_item("Forceps_02")
    
    assert "SAFE" in manager.check_breach("Scalpel_01")
    
    # Surgeon accidentally touches non-sterile light handle
    manager.contaminate_item("Forceps_02")
    assert "CRITICAL BREACH" in manager.check_breach("Forceps_02")
    print("surgical_sterile_field_manager: OK")
    return True

if __name__ == "__main__":
    self_test()
