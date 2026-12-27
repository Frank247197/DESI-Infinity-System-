from dataclasses import dataclass


@dataclass(frozen=True)
class LiteratureRecord:
    pmid: str
    title: str
    year: int
    evidence_tier: str
    summary_note: str


class PubMedConnector:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self.catalog: dict[str, LiteratureRecord] = {}

    def register_local_record(
        self,
        pmid: str,
        title: str,
        year: int,
        evidence_tier: str = "peer_reviewed_study",
        summary_note: str = "Local indexed reference record",
    ) -> dict[str, object]:
        rec = LiteratureRecord(
            pmid=pmid.strip(),
            title=title.strip(),
            year=year,
            evidence_tier=evidence_tier.strip().lower(),
            summary_note=summary_note.strip(),
        )
        self.catalog[rec.pmid] = rec
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "record": rec.__dict__,
            "clinical_authorization": False,
        }

    def search_local(self, keyword: str) -> list[dict[str, object]]:
        q = (keyword or "").strip().lower()
        return [
            r.__dict__
            for r in self.catalog.values()
            if not q or q in r.title.lower() or q in r.summary_note.lower() or q in r.pmid.lower()
        ]
