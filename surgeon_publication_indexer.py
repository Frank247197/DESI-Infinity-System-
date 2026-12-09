"""DESI Infinity System - Surgeon Publication Indexer (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class PublicationRecord:
    surgeon_id: str
    title: str
    year: int

    def is_recent(self) -> bool:
        return self.year >= 2020

def self_test() -> bool:
    assert PublicationRecord("S1", "New Surgery", 2023).is_recent() is True
    assert PublicationRecord("S1", "Old Surgery", 2010).is_recent() is False
    print("surgeon_publication_indexer: OK")
    return True

if __name__ == "__main__": self_test()
