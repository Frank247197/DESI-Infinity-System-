from dataclasses import dataclass


@dataclass(frozen=True)
class CurriculumUnit:
    code: str
    title: str
    subsystem: str
    learning_objectives: list[str]
    educational_only: bool = True


CURRICULUM_UNITS: dict[str, CurriculumUnit] = {
    "LAB_QC_101": CurriculumUnit(
        "LAB_QC_101",
        "Foundations of Laboratory Quality Control & Reference Ranges",
        "laboratory_intelligence",
        [
            "Interpret mean, SD, and CV% in simulated runs",
            "Distinguish educational reference intervals from clinical diagnosis",
        ],
    ),
    "HEME_COAG_201": CurriculumUnit(
        "HEME_COAG_201",
        "Red Cell Indices & Coagulation Pathway Fundamentals",
        "hematology",
        [
            "Review MCV, MCH, MCHC, and PT/INR/aPTT concepts",
            "Trace evidence citations across study materials",
        ],
    ),
}


class CurriculumModule:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def get_unit(self, code: str) -> CurriculumUnit | None:
        return CURRICULUM_UNITS.get(code.strip().upper())
