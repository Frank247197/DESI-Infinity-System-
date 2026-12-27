from dataclasses import dataclass


@dataclass(frozen=True)
class NanocarrierSpec:
    code: str
    carrier_class: str
    nominal_size_nm: float
    payload_type: str
    notes: str


NANOCARRIERS: dict[str, NanocarrierSpec] = {
    "LIPID_NP": NanocarrierSpec(
        "LIPID_NP",
        "Ionizable Lipid Nanoparticle",
        85.0,
        "Nucleic acid / research payload",
        "Research modeling parameters only; not clinical dosing guidance.",
    ),
    "POLYMERIC_MICELLE": NanocarrierSpec(
        "POLYMERIC_MICELLE",
        "Amphiphilic Block Copolymer Micelle",
        45.0,
        "Hydrophobic small-molecule research model",
        "Research simulation profile only.",
    ),
}


class NanocarrierProfile:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def get_carrier(self, code: str) -> NanocarrierSpec | None:
        return NANOCARRIERS.get(code.strip().upper())
