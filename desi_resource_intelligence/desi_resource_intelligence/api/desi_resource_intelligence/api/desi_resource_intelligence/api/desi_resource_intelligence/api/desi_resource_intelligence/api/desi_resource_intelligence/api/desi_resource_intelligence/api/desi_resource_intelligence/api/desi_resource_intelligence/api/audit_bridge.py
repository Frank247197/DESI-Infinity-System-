from ..audit import AuditLog
from pathlib import Path

class ResearchAudit:
    """Logs every research query for traceability and reproducibility."""

    def __init__(self, path: str | Path = "data/audit/research.jsonl"):
        self.audit = AuditLog(path)

    def log_query(self, query: str, results: dict):
        return self.audit.record("research_query", details={"query": query, "results": results})
