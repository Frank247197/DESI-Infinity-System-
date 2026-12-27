"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

MedicalLabBridge and attachment helper registering ATLAS_MED_LAB_V6_2_0.
"""

from typing import Any, Dict


class MedicalLabBridge:
    BRIDGE_ID = "ATLAS_MED_LAB_V6_2_0"
    SYSTEM = "DESI∞ INFINITY SYSTEM"
    VERSION = "V6.2.0"

    def metadata(self) -> Dict[str, str]:
        return {
            "bridge_id": self.BRIDGE_ID,
            "system": self.SYSTEM,
            "version": self.VERSION,
            "provider": "ATLAS Medical Intelligence",
        }


def attach_medical_lab_to_atlas(atlas_instance: Any) -> MedicalLabBridge:
    bridge = MedicalLabBridge()
    if hasattr(atlas_instance, "register_extension"):
        atlas_instance.register_extension(bridge.BRIDGE_ID, bridge)
    else:
        setattr(atlas_instance, "medical_lab_bridge", bridge)
    return bridge
