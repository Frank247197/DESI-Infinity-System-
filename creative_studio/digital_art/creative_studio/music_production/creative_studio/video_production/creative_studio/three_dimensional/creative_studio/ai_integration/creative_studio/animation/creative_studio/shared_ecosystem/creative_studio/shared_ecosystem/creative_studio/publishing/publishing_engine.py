"""DESI∞ Creative Studio - Publishing Engine (v6.2.0).

Handles creator portfolios, licensing, and copyright management.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class PortfolioItem:
    item_id: str
    title: str
    creator_id: str
    license_type: str # "All Rights Reserved", "Creative Commons", "Commercial"
    is_published: bool = False

class PublishingEngine:
    def __init__(self) -> None:
        self.items = {}

    def publish_item(self, item: PortfolioItem) -> str:
        if not item.license_type:
            return "ERROR: Must specify a license before publishing."
            
        item.is_published = True
        self.items[item.item_id] = item
        return f"PUBLISHED: '{item.title}' by {item.creator_id} under {item.license_type}."

    def unpublish_item(self, item_id: str) -> str:
        if item_id in self.items:
            self.items[item_id].is_published = False
            return "UNPUBLISHED: Item hidden from public gallery."
        return "ERROR: Item not found."

def self_test() -> bool:
    engine = PublishingEngine()
    art = PortfolioItem("ART1", "Neon Dreams", "Creator99", "Creative Commons")
    
    assert "PUBLISHED" in engine.publish_item(art)
    assert art.is_published is True
    print("publishing_engine: OK")
    return True

if __name__ == "__main__": self_test()
