"""ATLAS Physics Lab - Boolean Algebra (v6.2.0)."""
VERSION = "6.2.0"

class BooleanAlgebra:
    @staticmethod
    def AND(a: bool, b: bool) -> bool: return a and b
    
    @staticmethod
    def OR(a: bool, b: bool) -> bool: return a or b
    
    @staticmethod
    def NOT(a: bool) -> bool: return not a
    
    @staticmethod
    def NAND(a: bool, b: bool) -> bool: return not (a and b)
    
    @staticmethod
    def XOR(a: bool, b: bool) -> bool: return a != b

def self_test() -> bool:
    assert BooleanAlgebra.AND(True, False) is False
    assert BooleanAlgebra.OR(True, False) is True
    assert BooleanAlgebra.XOR(True, True) is False
    print("boolean_algebra: OK")
    return True

if __name__ == "__main__": self_test()
