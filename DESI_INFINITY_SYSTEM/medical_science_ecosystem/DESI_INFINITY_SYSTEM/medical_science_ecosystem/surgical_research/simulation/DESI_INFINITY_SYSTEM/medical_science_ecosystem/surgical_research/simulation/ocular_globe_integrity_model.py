"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Simulated ocular globe integrity and accidental rupture training model.
"""

from dataclasses import dataclass
from typing import Dict


@dataclass
class OcularGlobeState:
    model_id: str
    iop_mmhg: float = 16.0
    scleral_integrity_pct: float = 100.0
    ruptured: bool = False
    anterior_chamber_collapsed: bool = False
    repair_score: float = 0.0
    simulation_only: bool = True

    def apply_micro_cut_fault(self, depth_um: float, accidental: bool = True) -> Dict[str, object]:
        loss = min(100.0, max(0.0, depth_um * 0.12))
        self.scleral_integrity_pct = max(0.0, self.scleral_integrity_pct - loss)
        self.iop_mmhg = max(0.0, self.iop_mmhg - (loss * 0.18))

        if accidental and (self.scleral_integrity_pct < 45.0 or self.iop_mmhg < 4.0):
            self.ruptured = True
            self.anterior_chamber_collapsed = True

        return self.status()

    def perform_closure(self, viscoelastic_restored: bool, suture_tension_ok: bool) -> Dict[str, object]:
        if viscoelastic_restored:
            self.iop_mmhg = min(18.0, self.iop_mmhg + 9.0)
            self.repair_score += 40.0
        if suture_tension_ok:
            self.scleral_integrity_pct = min(100.0, self.scleral_integrity_pct + 45.0)
            self.repair_score += 60.0

        if self.scleral_integrity_pct >= 85.0 and self.iop_mmhg >= 10.0:
            self.ruptured = False
            self.anterior_chamber_collapsed = False

        return self.status()

    def status(self) -> Dict[str, object]:
        return {
            "model_id": self.model_id,
            "iop_mmhg": round(self.iop_mmhg, 2),
            "scleral_integrity_pct": round(self.scleral_integrity_pct, 2),
            "ruptured": self.ruptured,
            "anterior_chamber_collapsed": self.anterior_chamber_collapsed,
            "repair_score": round(self.repair_score, 1),
            "simulation_only": self.simulation_only,
        }
