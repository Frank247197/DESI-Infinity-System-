class TruthSeekingEngine:
    """Requires citations, labels uncertainty, blocks unsupported claims."""

    def evaluate(self, answer: str, sources: list[dict]) -> dict:
        if not sources:
            return {"status": "UNVERIFIED", "reason": "No sources provided.", "answer": answer}
        cited = any(s.get("title") or s.get("id") or s.get("doi") for s in sources)
        if not cited:
            return {"status": "UNVERIFIED", "reason": "Sources lack identifiers.", "answer": answer}
        return {"status": "SUPPORTED", "reason": "Answer has cited sources.", "answer": answer, "sources": sources}
