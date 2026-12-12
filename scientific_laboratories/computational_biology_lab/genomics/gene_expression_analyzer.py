"""ATLAS Biology Lab - Gene Expression Analyzer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class GeneExpression:
    gene_name: str
    control_rpkm: float
    treatment_rpkm: float

    def calculate_fold_change(self) -> float:
        if self.control_rpkm == 0:
            return float('inf') if self.treatment_rpkm > 0 else 1.0
        return round(self.treatment_rpkm / self.control_rpkm, 2)

    def is_upregulated(self) -> bool:
        return self.calculate_fold_change() >= 2.0

    def is_downregulated(self) -> bool:
        return self.calculate_fold_change() <= 0.5

def self_test() -> bool:
    up = GeneExpression("TP53", 10.0, 25.0)
    assert up.calculate_fold_change() == 2.5
    assert up.is_upregulated() is True
    
    down = GeneExpression("EGFR", 20.0, 5.0)
    assert down.calculate_fold_change() == 0.25
    assert down.is_downregulated() is True
    print("gene_expression_analyzer: OK")
    return True

if __name__ == "__main__": self_test()
