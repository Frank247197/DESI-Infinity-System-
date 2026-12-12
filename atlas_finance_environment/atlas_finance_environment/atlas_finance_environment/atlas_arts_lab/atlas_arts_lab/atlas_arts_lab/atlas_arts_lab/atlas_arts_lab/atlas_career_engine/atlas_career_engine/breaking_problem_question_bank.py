"""ATLAS Career - Breaking Problem Question Bank (v6.2.0).

Generates the toughest, most complex unsolved problems for the final exam.
"""
from dataclasses import dataclass
from atlas_career_engine.universal_degree_registry import DegreeProgram
VERSION = "6.2.0"

@dataclass
class BrutalQuestion:
    question_text: str
    time_limit_minutes: int
    requires_math: bool

class QuestionBank:
    def generate_question(self, program: DegreeProgram) -> BrutalQuestion:
        main = program.main_field.lower()
        
        if "astrophysics" in main:
            return BrutalQuestion("Derive the mathematical equation for a stable orbit inside a rotating black hole's ergosphere, proving if time travel is possible.", 180, True)
        elif "drug discovery" in main:
            return BrutalQuestion("Using quantum mechanics, calculate the binding affinity of a novel protein target to inhibit the replication of a hypothetical virus. Show all math.", 180, True)
        elif "synthetic biology" in main:
            return BrutalQuestion("Design a CRISPR sequence to eradicate a specific antibiotic-resistant bacteria without harming human gut microbiome.", 120, False)
        elif "cybersecurity" in main:
            return BrutalQuestion("A zero-day exploit just crashed the global banking mainframe. Write the patch and trace the hacker's IP through the Tor network.", 120, False)
        elif "neurosurgery" in main:
            return BrutalQuestion("A patient has an inoperable brainstem glioma. Design a nanobot delivery system that bypasses the blood-brain barrier.", 150, False)
        elif "aerospace" in main:
            return BrutalQuestion("Calculate the required thrust and thermal shielding to land a 50-ton payload on Mars using a nuclear thermal rocket.", 180, True)
        elif "algorithmic trading" in main:
            return BrutalQuestion("The Federal Reserve just raised interest rates by 200 bps. Write an algorithm to short the housing market and hedge against inflation.", 120, True)
        elif "corporate litigation" in main:
            return BrutalQuestion("Draft the Supreme Court appeal for a company being sued for $10B in a cross-border data privacy breach.", 120, False)
        elif "war correspondence" in main:
            return BrutalQuestion("You are in a war zone and have 10 minutes to verify a video showing a chemical weapon attack. Write the breaking news report.", 10, False)
        elif "concept art" in main:
            return BrutalQuestion("Design the visual aesthetic for an alien civilization that communicates entirely through bioluminescence. (Locked Studio).", 90, False)
        elif "bioethics" in main:
            return BrutalQuestion("Debate: Is it ethical to genetically modify an unborn child to be immune to all known diseases? Defend against the AI.", 60, False)
            
        return BrutalQuestion("Solve the unsolved Millennium Prize Problem in your field.", 180, True)

def self_test() -> bool:
    bank = QuestionBank()
    from atlas_career_engine.universal_degree_registry import DegreeProgram
    prog = DegreeProgram("Science", ["A", "B", "C", "D", "Astrophysics"])
    q = bank.generate_question(prog)
    assert "black hole" in q.question_text
    assert q.requires_math is True
    print("breaking_problem_question_bank: OK")
    return True

if __name__ == "__main__": self_test()
