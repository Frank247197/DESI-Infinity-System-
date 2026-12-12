"""ATLAS Career - PhD Paper Publishing Exam (v6.2.0).

Forces candidates to write and submit a short scientific paper during the test.
"""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class ScientificPaper:
    candidate_id: str
    title: str
    abstract: str
    methodology: str
    conclusion: str

class PhDPaperExam:
    def evaluate_paper(self, paper: ScientificPaper) -> str:
        if not paper.title or not paper.abstract:
            return "FAILED: Missing title or abstract."
            
        if len(paper.methodology) < 200:
            return "FAILED: Methodology is too short. A PhD requires rigor."
            
        if len(paper.conclusion) < 100:
            return "FAILED: Conclusion is weak."
            
        return f"PAPER ACCEPTED: '{paper.title}' meets the rigorous standards for ATLAS PhD Certification."

def self_test() -> bool:
    exam = PhDPaperExam()
    
    bad_paper = ScientificPaper("C1", "My Paper", "Abstract", "Short method", "Done")
    assert "FAILED" in exam.evaluate_paper(bad_paper)
    
    good_paper = ScientificPaper(
        "C2", "Quantum Entanglement in Neural Networks", 
        "A study on quantum effects...", 
        "We used a 12-qubit simulator to measure the coherence time across a topological grid..." * 5,
        "The results demonstrate a significant correlation between quantum state collapse and artificial neuron firing rates." * 3
    )
    assert "PAPER ACCEPTED" in exam.evaluate_paper(good_paper)
    print("phd_paper_publishing_exam: OK")
    return True

if __name__ == "__main__": self_test()
