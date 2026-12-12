"""ATLAS Career - Law Legal Capstone (v6.2.0).

Replaces the scientific paper for law students. They must draft a legal brief 
and argue a case against an ATLAS AI opposing counsel.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class CaseFile:
    case_id: str
    facts: str
    legal_precedent: str

@dataclass
class LegalBrief:
    argument: str
    citation: str
    conclusion: str

class LawCapstone:
    def evaluate_brief(self, case: CaseFile, brief: LegalBrief) -> str:
        if len(brief.argument) < 200:
            return "FAILED: Argument lacks depth."
            
        if case.legal_precedent not in brief.citation:
            return f"FAILED: You failed to cite the relevant precedent: {case.legal_precedent}."
            
        if "therefore" not in brief.conclusion.lower() and "respectfully" not in brief.conclusion.lower():
            return "FAILED: Conclusion lacks formal legal phrasing."
            
        return "PASSED: Legal brief successfully argues the case using appropriate precedent."

def self_test() -> bool:
    capstone = LawCapstone()
    case = CaseFile("C1", "A contract dispute regarding delivery delays.", "Hadley v. Baxendale")
    
    # Good Lawyer
    good_brief = LegalBrief("The defendant breached the contract by delaying delivery, causing foreseeable damages." + (" argument" * 30), "Hadley v. Baxendale", "Therefore, judgment should be entered for the plaintiff.")
    assert "PASSED" in capstone.evaluate_brief(case, good_brief)
    
    # Bad Lawyer
    bad_brief = LegalBrief("They broke the rules." + (" argument" * 30), "None", "Give us money.")
    assert "FAILED" in capstone.evaluate_brief(case, bad_brief)
    print("law_legal_capstone: OK")
    return True

if __name__ == "__main__": self_test()
