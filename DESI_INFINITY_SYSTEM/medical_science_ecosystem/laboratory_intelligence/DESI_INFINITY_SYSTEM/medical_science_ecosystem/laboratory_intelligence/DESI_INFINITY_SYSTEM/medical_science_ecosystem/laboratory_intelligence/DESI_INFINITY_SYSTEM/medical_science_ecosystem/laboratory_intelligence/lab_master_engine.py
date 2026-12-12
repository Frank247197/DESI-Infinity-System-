from DESI_INFINITY_SYSTEM.medical_science_ecosystem.laboratory_intelligence.lab_test_database import LabTestDatabase
from DESI_INFINITY_SYSTEM.medical_science_ecosystem.laboratory_intelligence.laboratory_fishbone_engine import LaboratoryFishboneEngine
from DESI_INFINITY_SYSTEM.medical_science_ecosystem.laboratory_intelligence.laboratory_units_converter import LaboratoryUnitsConverter
from DESI_INFINITY_SYSTEM.medical_science_ecosystem.laboratory_intelligence.reference_range_manager import ReferenceRangeManager
from DESI_INFINITY_SYSTEM.medical_science_ecosystem.laboratory_intelligence.laboratory_quality_control import LaboratoryQualityControl


class LabMasterEngine:
    def __init__(self):
        self.version = "V6.2.0"
        self.tests = LabTestDatabase()
        self.fishbone = LaboratoryFishboneEngine()
        self.units = LaboratoryUnitsConverter()
        self.ranges = ReferenceRangeManager()
        self.qc = LaboratoryQualityControl()

    def summary(self) -> dict[str, object]:
        return {
            "system": "DESI∞ INFINITY SYSTEM",
            "intelligence": "ATLAS",
            "version": self.version,
            "subsystem": "laboratory_intelligence",
            "available_panels": list(self.tests._tests.keys()),
        }
