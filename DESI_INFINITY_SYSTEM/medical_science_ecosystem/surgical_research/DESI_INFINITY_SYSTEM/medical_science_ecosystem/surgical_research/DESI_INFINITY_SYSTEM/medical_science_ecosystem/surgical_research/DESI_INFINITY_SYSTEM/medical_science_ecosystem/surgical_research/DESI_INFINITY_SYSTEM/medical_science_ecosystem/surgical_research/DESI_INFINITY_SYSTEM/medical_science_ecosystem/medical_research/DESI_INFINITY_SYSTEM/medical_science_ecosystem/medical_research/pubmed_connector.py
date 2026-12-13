from dataclasses import dataclass


@dataclass(frozen=True)
class LiteratureRecord:
    pmid: str
    title: str
    authors: list[str]
    journal: str
    year: int
    evidence_tier: str


class PubMedConnector:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self._seed_records: list[LiteratureRecord] = [
            LiteratureRecord(
                pmid="38192014",
                title="Structured Evidence Classification in Biomedical Research Workflows",
                authors=["A. Patel", "M. Lindqvist"],
                journal="Journal of Biomedical Informatics",
                year=2024,
                evidence_tier="peer_reviewed_review",
            ),
            LiteratureRecord(
                pmid="37904512",
                title="Whole-Slide Digital Pathology Quality & Annotation Standards",
                authors=["S. Chen", "R. Kowalski"],
                journal="Modern Pathology Research",
                year=2023,
                evidence_tier="peer_reviewed_study",
            ),
        ]

    def search(self, keyword: str) -> dict[str, object]:
        q = keyword.strip().lower()
        hits = [
            {
                "pmid": r.pmid,
                "title": r.title,
                "authors": r.authors,
                "journal": r.journal,
                "year": r.year,
                "evidence_tier": r.evidence_tier,
                "citation": f"PMID:{r.pmid} ({r.journal}, {r.year})",
            }
            for r in self._seed_records
            if q in r.title.lower() or q in r.journal.lower() or q in r.pmid.lower()
        ]
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "query": keyword,
            "count": len(hits),
            "results": hits,
        }
