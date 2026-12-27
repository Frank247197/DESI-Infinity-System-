class JournalIndexer:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self.entries: list[dict[str, object]] = []

    def add_entry(self, citation_id: str, title: str, source_tier: str) -> dict[str, object]:
        record = {
            "citation_id": citation_id,
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "title": title,
            "source_tier": source_tier,
            "traceable": bool(citation_id.strip()),
        }
        self.entries.append(record)
        return record
