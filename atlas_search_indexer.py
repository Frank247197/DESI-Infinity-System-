"""DESI Infinity System - ATLAS Search Indexer (v6.2.0).

Handles web crawling, indexing, and ranking for the ATLAS Search Engine.
"""
from dataclasses import dataclass
from typing import List, Dict
VERSION = "6.2.0"

@dataclass
class WebPage:
    url: str
    title: str
    content: str
    page_rank_score: float

class SearchIndexer:
    def __init__(self) -> None:
        self.index: Dict[str, List[WebPage]] = {}

    def crawl_and_index(self, page: WebPage) -> str:
        # Tokenize content for the inverted index
        keywords = set(page.content.lower().split())
        
        for keyword in keywords:
            if keyword not in self.index:
                self.index[keyword] = []
            self.index[keyword].append(page)
            
        return f"INDEXED: {page.url} with {len(keywords)} keywords."

    def search(self, query: str) -> List[WebPage]:
        keywords = query.lower().split()
        if not keywords:
            return []
            
        # Simple intersection of results
        results = self.index.get(keywords[0], [])
        for kw in keywords[1:]:
            results = [r for r in results if r in self.index.get(kw, [])]
            
        # Sort by PageRank
        return sorted(results, key=lambda x: x.page_rank_score, reverse=True)

def self_test() -> bool:
    search = SearchIndexer()
    search.crawl_and_index(WebPage("mit.edu", "MIT", "Research and science", 9.5))
    search.crawl_and_index(WebPage("blog.com", "Blog", "Science fair", 2.0))
    
    results = search.search("science")
    assert len(results) == 2
    assert results[0].url == "mit.edu" # Higher PageRank first
    print("atlas_search_indexer: OK")
    return True

if __name__ == "__main__": self_test()
