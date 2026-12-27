"""DESI∞ INFINITY SYSTEM V6.2.0 — ATLAS Medical Intelligence.

Structured laboratory panel report builder with explicit safety framing.
"""

from dataclasses import dataclass
from typing import Dict, List


@dataclass
class LabPanelReport:
    panel_name: str
    results: Dict[str, str]
    citations: List[str]
    disclaimer: str = (
        "Educational/research simulation only — not autonomous clinical authorization."
    )

    def to_summary(self) -> str:
        lines = [f"Panel: {self.panel_name}", f"Notice: {self.disclaimer}"]
        for analyte, reading in self.results.items():
            lines.append(f"  - {analyte}: {reading}")
        lines.append(f"Citations: {', '.join(self.citations) if self.citations else 'NONE_PROVIDED'}")
        return "\n".join(lines)
