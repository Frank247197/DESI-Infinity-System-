from dataclasses import dataclass


@dataclass(frozen=True)
class HematologyTopic:
    code: str
    title: str
    summary: str
    key_markers: list[str]
    source_ref: str


HEMATOLOGY_TOPICS: dict[str, HematologyTopic] = {
    "CBC_OVERVIEW": HematologyTopic(
        "CBC_OVERVIEW",
        "Complete Blood Count & Red Cell Indices",
        "Educational overview of RBC count, hemoglobin, hematocrit, MCV, MCH, MCHC, and RDW.",
        ["MCV", "MCH", "MCHC", "RDW", "Retics"],
        "Educational Hematology Reference",
    ),
    "COAG_CASCADE": HematologyTopic(
        "COAG_CASCADE",
        "Intrinsic, Extrinsic & Common Coagulation Pathways",
        "Structured educational study of PT/INR, aPTT, fibrinogen, and platelet hemostasis.",
        ["PT/INR", "aPTT", "Fibrinogen", "Platelets"],
        "Educational Hemostasis Reference",
    ),
}


class HematologyKnowledge:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def get_topic(self, code: str) -> HematologyTopic | None:
        return HEMATOLOGY_TOPICS.get(code.strip().upper())
