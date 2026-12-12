"""ATLAS Chemistry Lab - Molecule Builder (v6.2.0)."""
from dataclasses import dataclass, field
from typing import List
VERSION = "6.2.0"

@dataclass
class Atom:
    symbol: str
    x: float
    y: float

@dataclass
class Molecule:
    name: str
    atoms: List[Atom] = field(default_factory=list)

    def add_atom(self, atom: Atom) -> None:
        self.atoms.append(atom)

    def calculate_molecular_weight(self, periodic_table) -> float:
        total_mass = 0.0
        for atom in self.atoms:
            total_mass += periodic_table.get_mass(atom.symbol)
        return round(total_mass, 4)

def self_test() -> bool:
    # Simple mock periodic table for testing
    class MockTable:
        def get_mass(self, sym): return {"H": 1.0, "O": 16.0}.get(sym, 0.0)
    
    water = Molecule("H2O")
    water.add_atom(Atom("H", 0, 0))
    water.add_atom(Atom("H", 1, 0))
    water.add_atom(Atom("O", 0, 1))
    
    assert water.calculate_molecular_weight(MockTable()) == 18.0
    print("molecule_builder: OK")
    return True

if __name__ == "__main__": self_test()
