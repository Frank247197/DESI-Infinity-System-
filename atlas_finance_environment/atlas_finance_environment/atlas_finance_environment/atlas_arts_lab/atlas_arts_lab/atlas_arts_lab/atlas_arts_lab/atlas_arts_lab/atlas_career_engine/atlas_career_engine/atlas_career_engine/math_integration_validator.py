"""ATLAS Career - Math Integration Validator (v6.2.0).

Enforces the rule that every scientific subject must include Mathematics.
"""
from atlas_career_engine.universal_degree_registry import DegreeRegistry, DegreeProgram
VERSION = "6.2.0"

class MathValidator:
    def __init__(self) -> None:
        self.science_fields = ["Science", "Engineering", "Medical", "Business"]

    def validate_curriculum(self, program: DegreeProgram) -> str:
        if program.broad_field in self.science_fields:
            if "Mathematics" not in program.subjects:
                return f"ERROR: {program.broad_field} programs MUST include Mathematics."
            return f"VALID: {program.broad_field} program includes mandatory Mathematics."
            
        return f"VALID: {program.broad_field} program (Math optional)."

def self_test() -> bool:
    validator = MathValidator()
    from atlas_career_engine.universal_degree_registry import DegreeProgram
    
    good_prog = DegreeProgram("Science", ["Mathematics", "B", "C", "D", "Astrophysics"])
    assert "VALID" in validator.validate_curriculum(good_prog)
    
    bad_prog = DegreeProgram("Science", ["English", "B", "C", "D", "Astrophysics"])
    assert "ERROR" in validator.validate_curriculum(bad_prog)
    print("math_integration_validator: OK")
    return True

if __name__ == "__main__": self_test()
