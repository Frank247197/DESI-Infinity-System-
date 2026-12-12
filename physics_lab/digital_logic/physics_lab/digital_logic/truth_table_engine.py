"""ATLAS Physics Lab - Truth Table Engine (v6.2.0)."""
from typing import List, Dict, Callable
import itertools
VERSION = "6.2.0"

class TruthTable:
    @staticmethod
    def generate(num_inputs: int, logic_func: Callable) -> List[Dict]:
        if num_inputs <= 0: raise ValueError("Must have at least 1 input.")
        
        table = []
        # Generate all combinations of True/False
        for inputs in itertools.product([False, True], repeat=num_inputs):
            result = logic_func(*inputs)
            row = {f"In{i+1}": val for i, val in enumerate(inputs)}
            row["Output"] = result
            table.append(row)
            
        return table

def self_test() -> bool:
    # Test AND gate truth table
    tt = TruthTable.generate(2, lambda a, b: a and b)
    assert len(tt) == 4
    assert tt[0]["Output"] is False # F, F
    assert tt[3]["Output"] is True  # T, T
    print("truth_table_engine: OK")
    return True

if __name__ == "__main__": self_test()
