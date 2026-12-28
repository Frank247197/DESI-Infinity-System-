from .key_manager import KeyManager
from .research_engines import PubMedEngine, ArxivEngine, OpenAlexEngine
from ..policy import GovernancePolicy


class ResearchOrchestrator:
    """Routes a user query to research engines behind the scenes."""

    def __init__(self, policy: GovernancePolicy | None = None):
        self.keys = KeyManager()
        self.policy = policy or GovernancePolicy()
        self.engines = []

        if self.keys.has("PUBMED_API_KEY"):
            self.engines.append(PubMedEngine(self.keys.get("PUBMED_API_KEY")))
        else:
            self.engines.append(PubMedEngine())

        self.engines.append(ArxivEngine())

        if self.keys.has("OPENALEX_API_KEY"):
            self.engines.append(OpenAlexEngine(self.keys.get("OPENALEX_API_KEY")))
        else:
            self.engines.append(OpenAlexEngine())

    def search(self, query: str, limit: int = 5) -> dict:
        results = {}
        for engine in self.engines:
            try:
                results[engine.name] = engine.search(query, limit=limit)
            except Exception as exc:
                results[engine.name] = {"error": str(exc)}
        return {"query": query, "results": results}
