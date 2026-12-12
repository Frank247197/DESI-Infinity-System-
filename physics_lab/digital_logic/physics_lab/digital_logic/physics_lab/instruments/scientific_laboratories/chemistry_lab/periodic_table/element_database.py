"""ATLAS Chemistry Lab - Element Database (v6.2.0)."""
from dataclasses import dataclass
from typing import Dict
VERSION = "6.2.0"

@dataclass
class Element:
    atomic_number: int
    symbol: str
    name: str
    atomic_mass: float

class PeriodicTable:
    def __init__(self) -> None:
        self.elements: Dict[str, Element] = {}
        # Seed with a few elements
        self.add_element(Element(1, "H", "Hydrogen", 1.008))
        self.add_element(Element(2, "He", "Helium", 4.0026))
        self.add_element(Element(6, "C", "Carbon", 12.011))
        self.add_element(Element(8, "O", "Oxygen", 15.999))

    def add_element(self, el: Element) -> None:
        self.elements[el.symbol] = el

    def get_mass(self, symbol: str) -> float:
        if symbol not in self.elements:
            raise ValueError(f"Element {symbol} not found.")
        return self.elements[symbol].atomic_mass

def self_test() -> bool:
    pt = PeriodicTable()
    assert pt.get_mass("C") == 12.011
    assert pt.get_mass("H") == 1.008
    print("element_database: OK")
    return True

if __name__ == "__main__": self_test()
