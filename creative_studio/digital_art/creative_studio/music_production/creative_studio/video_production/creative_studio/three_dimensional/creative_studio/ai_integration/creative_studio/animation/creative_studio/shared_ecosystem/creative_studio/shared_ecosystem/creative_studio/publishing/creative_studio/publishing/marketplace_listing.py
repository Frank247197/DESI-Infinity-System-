"""DESI∞ Creative Studio - Marketplace Listing (v6.2.0).

Handles selling creative assets (brushes, templates, audio) and revenue splits.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class MarketplaceAsset:
    asset_id: str
    title: str
    price_usd: float
    creator_id: str
    is_approved: bool = False

class MarketplaceListing:
    def __init__(self) -> None:
        self.platform_fee_pct = 0.20 # ATLAS takes 20%
        self.listings = {}

    def submit_for_review(self, asset: MarketplaceAsset) -> str:
        if asset.price_usd <= 0:
            return "ERROR: Price must be > 0."
        self.listings[asset.asset_id] = asset
        return f"SUBMITTED: '{asset.title}' sent for moderation."

    def purchase_asset(self, asset_id: str, buyer_id: str) -> str:
        if asset_id not in self.listings:
            return "ERROR: Asset not found."
            
        asset = self.listings[asset_id]
        if not asset.is_approved:
            return "ERROR: Asset is pending moderation."
            
        platform_cut = asset.price_usd * self.platform_fee_pct
        creator_cut = asset.price_usd - platform_cut
        
        return f"PURCHASE SUCCESS: {buyer_id} bought '{asset.title}'. Creator earned ${creator_cut:.2f}. ATLAS earned ${platform_cut:.2f}."

def self_test() -> bool:
    market = MarketplaceListing()
    brush = MarketplaceAsset("B1", "Custom Oil Brush", 5.00, "Creator99", is_approved=True)
    
    market.submit_for_review(brush)
    assert "SUCCESS" in market.purchase_asset("B1", "Buyer123")
    print("marketplace_listing: OK")
    return True

if __name__ == "__main__": self_test()
