"""DESI Infinity System - ATLAS Culinary & Hospitality Engine (v6.2.0).

Generates recipes based on available ingredients and calculates food costs.
"""
from dataclasses import dataclass
from typing import List
VERSION = "6.2.0"

@dataclass
class Pantry:
    ingredients: List[str]
    budget: float

class CulinaryEngine:
    def suggest_recipe(self, pantry: Pantry) -> str:
        items = [i.lower() for i in pantry.ingredients]
        
        if "chicken" in items and "rice" in items:
            return "RECIPE: Chicken Fried Rice. Total estimated cost: $5.00. Prep time: 20 mins."
        if "pasta" in items and "tomato" in items:
            return "RECIPE: Marinara Pasta. Total estimated cost: $3.00. Prep time: 15 mins."
        return "RECIPE: Chef's Salad (using available fresh ingredients)."

def self_test() -> bool:
    engine = CulinaryEngine()
    pantry = Pantry(["Chicken", "Rice", "Broccoli"], 20.0)
    assert "Chicken Fried Rice" in engine.suggest_recipe(pantry)
    print("atlas_culinary_hospitality_engine: OK")
    return True

if __name__ == "__main__": self_test()
