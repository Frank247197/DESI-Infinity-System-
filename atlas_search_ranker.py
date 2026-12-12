"""DESI Infinity System - ATLAS Search Ranker (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SearchResult:
    url: str
    keyword_score: float
    page_rank_score: float
    domain_authority: float

class SearchRanker:
    def rank_results(self, results: list[SearchResult]) -> list[SearchResult]:
        # A combined score to rank results
        def calculate_final_score(r: SearchResult) -> float:
            # Weights: Keyword relevance (50%), PageRank (30%), Domain Authority (20%)
            return (r.keyword_score * 0.5) + (r.page_rank_score * 0.3) + (r.domain_authority * 0.2)
            
        return sorted(results, key=calculate_final_score, reverse=True)

def self_test() -> bool:
    ranker = SearchRanker()
    results = [
        SearchResult("low.com", 0.9, 0.2, 0.1),  # High keyword, low authority
        SearchResult("mit.edu", 0.5, 0.9, 0.9)   # Medium keyword, massive authority
    ]
    
    ranked = ranker.rank_results(results)
    # mit.edu should win because PageRank and Authority are much higher
    assert ranked[0].url == "mit.edu"
    print("atlas_search_ranker: OK")
    return True

if __name__ == "__main__": self_test()
