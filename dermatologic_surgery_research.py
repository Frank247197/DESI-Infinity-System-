"""DESI Infinity System - Dermatologic Surgery Research (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SkinLesion:
    is_recurrent: bool
    location: str # Face, Back, Extremity

    def choose_excision(self) -> str:
        if self.is_recurrent or self.location.lower() == "face":
            return "SURGERY: Mohs Micrographic Surgery (tissue-sparing)."
        return "SURGERY: Wide Local Excision."

def self_test() -> bool:
    assert "Mohs" in SkinLesion(False, "Face").choose_excision()
    assert "Wide Local" in SkinLesion(False, "Back").choose_excision()
    print("dermatologic_surgery_research: OK")
    return True

if __name__ == "__main__": self_test()
