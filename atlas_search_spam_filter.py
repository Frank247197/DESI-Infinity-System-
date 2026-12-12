"""DESI Infinity System - ATLAS Search Spam Filter (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class WebPageData:
    url: str
    word_count: int
    keyword_density: float # e.g., 0.8 means 80% of the page is one keyword
    has_hidden_text: bool

class SpamFilter:
    def is_spam(self, page: WebPageData) -> bool:
        # Heuristics for spam
        if page.word_count < 100:
            return True # Too thin
            
        if page.keyword_density > 0.6:
            return True # Keyword stuffing
            
        if page.has_hidden_text:
            return True # Black hat SEO
            
        return False

    def filter_results(self, pages: list[WebPageData]) -> list[WebPageData]:
        return [p for p in pages if not self.is_spam(p)]

def self_test() -> bool:
    spam_filter = SpamFilter()
    pages = [
        WebPageData("spam.com", 50, 0.9, True),
        WebPageData("good.com", 1500, 0.05, False)
    ]
    
    clean_pages = spam_filter.filter_results(pages)
    assert len(clean_pages) == 1
    assert clean_pages[0].url == "good.com"
    print("atlas_search_spam_filter: OK")
    return True

if __name__ == "__main__": self_test()
