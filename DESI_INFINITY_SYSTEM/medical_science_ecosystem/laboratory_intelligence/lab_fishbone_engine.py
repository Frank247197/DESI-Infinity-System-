from dataclasses import dataclass


@dataclass(frozen=True)
class FishboneCause:
    category: str
    cause: str
    impact: str
    verification_step: str


class LabFishboneEngine:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def build_root_cause_tree(self, discrepancy: str, domain: str = "laboratory_intelligence") -> dict[str, object]:
        branches: list[FishboneCause] = [
            FishboneCause(
                category="specimen",
                cause="Pre-analytical handling, labeling, or storage deviation",
                impact="May alter analyte stability or cellular morphology",
                verification_step="Audit collection timestamp, tube type, and transport log",
            ),
            FishboneCause(
                category="method_reagent",
                cause="Reagent lot shift, calibration drift, or assay interference",
                impact="Systematic bias or unexpected variance across run",
                verification_step="Review control chart trends, lot certificate, and calibration curve",
            ),
            FishboneCause(
                category="instrument",
                cause="Optical/fluidic alignment or temperature control fluctuation",
                impact="Precision degradation or sample carryover",
                verification_step="Inspect maintenance logs, diagnostics, and blank checks",
            ),
            FishboneCause(
                category="environment_personnel",
                cause="Ambient condition shift or protocol step variation",
                impact="Increased dispersion or workflow mismatch",
                verification_step="Verify bench environment log and SOP adherence checklist",
            ),
        ]
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "domain": domain,
            "discrepancy": discrepancy,
            "branches": [b.__dict__ for b in branches],
            "clinical_authorization": False,
        }
