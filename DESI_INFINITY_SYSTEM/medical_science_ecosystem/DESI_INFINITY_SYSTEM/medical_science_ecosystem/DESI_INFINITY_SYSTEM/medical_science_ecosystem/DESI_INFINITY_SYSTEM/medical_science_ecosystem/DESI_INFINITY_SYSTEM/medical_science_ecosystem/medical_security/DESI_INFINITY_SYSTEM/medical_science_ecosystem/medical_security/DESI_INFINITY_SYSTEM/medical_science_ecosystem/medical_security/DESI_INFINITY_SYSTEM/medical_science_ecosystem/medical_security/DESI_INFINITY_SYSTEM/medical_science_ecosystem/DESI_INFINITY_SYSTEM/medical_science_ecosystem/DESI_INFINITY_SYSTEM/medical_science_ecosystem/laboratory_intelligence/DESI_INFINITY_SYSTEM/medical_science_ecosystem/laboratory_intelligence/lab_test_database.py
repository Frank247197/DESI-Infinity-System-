from dataclasses import dataclass


@dataclass(frozen=True)
class LabTestSpec:
    code: str
    name: str
    category: str
    specimen: str
    fishbone_group: str
    interpretation_note: str
    source_ref: str


DEFAULT_LAB_TESTS: dict[str, LabTestSpec] = {
    "CBC": LabTestSpec("CBC", "Complete Blood Count", "Hematology", "EDTA Whole Blood", "hematology", "Evaluates WBC, RBC, hemoglobin, hematocrit, and platelets.", "ASCP/ICSH Reference"),
    "BMP": LabTestSpec("BMP", "Basic Metabolic Panel", "Clinical Chemistry", "Serum / Lithium Heparin", "electrolytes_renal", "Covers Na, K, Cl, HCO3, BUN, creatinine, glucose, and Ca.", "IFCC/Tietz Clinical Chem"),
    "LFT": LabTestSpec("LFT", "Liver Function Panel", "Clinical Chemistry", "Serum", "hepatic", "Covers ALT, AST, ALP, total/direct bilirubin, and albumin.", "AASLD/Tietz Reference"),
    "INR": LabTestSpec("INR", "International Normalized Ratio", "Coagulation", "Citrated Plasma", "coagulation", "Standardizes prothrombin time across thromboplastin reagents.", "ISTH Coagulation Guide"),
}


class LabTestDatabase:
    def __init__(self):
        self.version = "V6.2.0"
        self._tests: dict[str, LabTestSpec] = dict(DEFAULT_LAB_TESTS)

    def get_test(self, code: str) -> LabTestSpec | None:
        return self._tests.get(code.strip().upper())

    def search(self, query: str) -> list[LabTestSpec]:
        q = query.strip().lower()
        return [t for t in self._tests.values() if q in t.code.lower() or q in t.name.lower() or q in t.category.lower()]
