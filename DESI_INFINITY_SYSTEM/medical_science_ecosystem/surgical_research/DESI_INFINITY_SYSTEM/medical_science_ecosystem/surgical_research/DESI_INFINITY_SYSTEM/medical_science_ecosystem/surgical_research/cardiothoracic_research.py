from dataclasses import dataclass


@dataclass(frozen=True)
class CardioThoracicModule:
    code: str
    title: str
    anatomical_focus: str
    research_scope: str
    source_ref: str


CARDIO_MODULES: dict[str, CardioThoracicModule] = {
    "VALVE_DYNAMICS": CardioThoracicModule(
        "VALVE_DYNAMICS",
        "Aortic & Mitral Hemodynamic Model",
        "Left ventricular outflow tract, aortic root, and chordae tendineae",
        "Research simulation of pressure-flow relationships and anatomical layers.",
        "Cardiothoracic Research & Physiology Reference",
    ),
    "CABG_PATHWAYS": CardioThoracicModule(
        "CABG_PATHWAYS",
        "Coronary Arterial Territory & Graft Mapping",
        "LAD, LCx, RCA territories and internal mammary conduit anatomy",
        "Educational anatomical mapping and surgical pathway study.",
        "Educational Cardiothoracic Atlas",
    ),
}


class CardiothoracicResearch:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def get_module(self, code: str) -> CardioThoracicModule | None:
        return CARDIO_MODULES.get(code.strip().upper())
