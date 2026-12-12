"""ATLAS Career - Elite Degree Tracks (v6.2.0).

Defines the exact 5-subject structure for Business, Finance, Humanities, and Arts.
Ensures Math is included in Business/Finance, and the 5th subject is the brutal specialization.
"""
from dataclasses import dataclass
from typing import Dict
VERSION = "6.2.0"

@dataclass
class EliteTrack:
    broad_field: str
    subjects: list[str] # Must be exactly 5
    
    @property
    def main_field(self) -> str:
        return self.subjects[-1]

class EliteDegreeRegistry:
    def __init__(self) -> None:
        self.tracks: Dict[str, EliteTrack] = {
            
            # --- BUSINESS & FINANCE (High-Stakes) ---
            "Business & Finance": EliteTrack(
                "Business", 
                ["Quantitative Methods (Math)", "Financial Accounting", "Micro/Macroeconomics", "Corporate Strategy", "Algorithmic Trading & Venture Capital"]
            ),
            "Entrepreneurship": EliteTrack(
                "Business", 
                ["Business Mathematics", "Marketing", "Supply Chain Management", "Financial Modeling", "Global Startup Scaling"]
            ),
            
            # --- HUMANITIES (Logic & Society) ---
            "Humanities": EliteTrack(
                "Humanities", 
                ["Formal Logic", "Philosophy & Ethics", "Political Science", "Sociology", "Geopolitics & International Diplomacy"]
            ),
            "Law & Justice": EliteTrack(
                "Humanities", 
                ["Logical Reasoning", "Constitutional Law", "Criminal Law", "International Law", "Corporate Litigation & Supreme Court Advocacy"]
            ),
            
            # --- ARTS & MEDIA (Creative & Performance) ---
            "Performing Arts": EliteTrack(
                "Arts", 
                ["Art History", "Voice & Movement", "Improvisation", "Screenplay Analysis", "Directing & Film Production"]
            ),
            "Journalism & Media": EliteTrack(
                "Arts", 
                ["Media Ethics", "Investigative Reporting", "Broadcast Journalism", "Media Law", "War Correspondence & Crisis Reporting"]
            ),
            "Visual Arts": EliteTrack(
                "Arts", 
                ["Art History", "Color Theory", "Anatomy for Artists", "Digital Illustration", "3D Concept Art & Virtual Reality Design"]
            )
        }

    def get_track(self, track_name: str) -> EliteTrack:
        if track_name not in self.tracks:
            raise ValueError(f"Track '{track_name}' not found.")
        return self.tracks[track_name]

def self_test() -> bool:
    registry = EliteDegreeRegistry()
    
    # Test Business Track
    business = registry.get_track("Business & Finance")
    assert len(business.subjects) == 5
    assert "Quantitative Methods (Math)" in business.subjects
    assert business.main_field == "Algorithmic Trading & Venture Capital"
    
    # Test Humanities Track
    humanities = registry.get_track("Humanities")
    assert humanities.main_field == "Geopolitics & International Diplomacy"
    
    # Test Arts Track
    arts = registry.get_track("Performing Arts")
    assert arts.main_field == "Directing & Film Production"
    
    print("elite_degree_tracks: OK")
    return True

if __name__ == "__main__": self_test()
