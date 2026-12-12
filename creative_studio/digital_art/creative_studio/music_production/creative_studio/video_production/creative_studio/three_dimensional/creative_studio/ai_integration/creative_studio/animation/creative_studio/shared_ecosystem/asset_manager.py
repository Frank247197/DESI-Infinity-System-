"""DESI∞ Creative Studio - Asset Manager (v6.2.0).

Handles importing, tagging, searching, and versioning creative assets.
"""
from dataclasses import dataclass, field
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class Asset:
    asset_id: str
    name: str
    file_type: str # "brush", "sample", "texture", "font"
    tags: List[str] = field(default_factory=list)
    version: int = 1

class AssetManager:
    def __init__(self) -> None:
        self.assets: Dict[str, Asset] = {}

    def import_asset(self, asset: Asset) -> str:
        if asset.asset_id in self.assets:
            # Increment version if it exists
            existing = self.assets[asset.asset_id]
            existing.version += 1
            return f"UPDATED: {asset.name} is now v{existing.version}."
            
        self.assets[asset.asset_id] = asset
        return f"IMPORTED: {asset.name} (v1)."

    def search_by_tag(self, tag: str) -> List[Asset]:
        tag = tag.lower()
        return [a for a in self.assets.values() if tag in [t.lower() for t in a.tags]]

def self_test() -> bool:
    manager = AssetManager()
    manager.import_asset(Asset("A1", "Watercolor Brush", "brush", ["art", "paint"]))
    manager.import_asset(Asset("A2", "Kick Drum", "sample", ["music", "drums"]))
    
    assert len(manager.search_by_tag("music")) == 1
    assert "UPDATED" in manager.import_asset(Asset("A1", "Watercolor Brush v2", "brush"))
    print("asset_manager: OK")
    return True

if __name__ == "__main__": self_test()
