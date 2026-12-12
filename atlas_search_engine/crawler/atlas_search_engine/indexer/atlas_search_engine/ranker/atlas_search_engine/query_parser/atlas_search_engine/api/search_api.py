"""ATLAS Search Engine - Search API (v6.2.0).

Connects the crawler, index, and ranker into a single search endpoint.
"""
from typing import List, Dict
from atlas_search_engine.indexer.inverted_index import InvertedIndex
from atlas_search_engine.ranker.pagerank import PageRank
VERSION = "6.2.0"

class SearchAPI:
    def __init__(self) -> None:
        self.index = InvertedIndex()
        self.ranker = PageRank()

    def execute_search(self, query: str, web_graph: Dict[str, List[str]]) -> List[str]:
        # 1. Find matching documents using the Inverted Index
        matching_docs = self.index.search(query)
        
        if not matching_docs:
            return []
            
        # 2. Rank the results using PageRank
        ranks = self.ranker.calculate(web_graph)
        
        # 3. Sort documents by their PageRank score
        sorted_results = sorted(
            list(matching_docs), 
            key=lambda doc: ranks.get(doc, 0.0), 
            reverse=True
        )
        
        return sorted_results

def self_test() -> bool:
    api = SearchAPI()
    api.index.add_document("D1", "MIT physics research")
    api.index.add_document("D2", "Stanford physics research")
    
    graph = {"D1": ["D2"], "D2": ["D1"]}
    
    results = api.execute_search("physics", graph)
    assert len(results) == 2
    print("search_api: OK")
    return True

if __name__ == "__main__": self_test()
