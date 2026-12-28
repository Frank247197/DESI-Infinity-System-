import requests

class ResearchEngine:
    name = "base"

    def search(self, query: str, limit: int = 10) -> list[dict]:
        raise NotImplementedError


class PubMedEngine(ResearchEngine):
    name = "pubmed"
    BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"

    def __init__(self, api_key: str = ""):
        self.api_key = api_key

    def search(self, query: str, limit: int = 10) -> list[dict]:
        params = {"db": "pubmed", "term": query, "retmax": limit, "retmode": "json"}
        if self.api_key:
            params["api_key"] = self.api_key
        res = requests.get(self.BASE + "esearch.fcgi", params=params, timeout=20)
        res.raise_for_status()
        ids = res.json().get("esearchresult", {}).get("idlist", [])
        return [{"source": "pubmed", "id": i} for i in ids]


class ArxivEngine(ResearchEngine):
    name = "arxiv"
    BASE = "http://export.arxiv.org/api/query"

    def search(self, query: str, limit: int = 10) -> list[dict]:
        params = {"search_query": f"all:{query}", "max_results": limit}
        res = requests.get(self.BASE, params=params, timeout=20)
        res.raise_for_status()
        return [{"source": "arxiv", "raw_xml": res.text}]


class OpenAlexEngine(ResearchEngine):
    name = "openalex"
    BASE = "https://api.openalex.org/works"

    def __init__(self, api_key: str = ""):
        self.api_key = api_key

    def search(self, query: str, limit: int = 10) -> list[dict]:
        params = {"search": query, "per-page": limit}
        if self.api_key:
            params["api_key"] = self.api_key
        res = requests.get(self.BASE, params=params, timeout=20)
        res.raise_for_status()
        results = res.json().get("results", [])
        return [{"source": "openalex", "title": r.get("title"), "doi": r.get("doi")} for r in results]
