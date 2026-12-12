"""ATLAS Search Engine - Web Crawler (v6.2.0)."""
from dataclasses import dataclass
from typing import List, Set
VERSION = "6.2.0"

@dataclass
class CrawlResult:
    url: str
    status_code: int
    html_content: str
    links_found: List[str]

class WebCrawler:
    def __init__(self) -> None:
        self.visited_urls: Set[str] = set()

    def crawl_page(self, url: str) -> CrawlResult:
        if url in self.visited_urls:
            return CrawlResult(url, 200, "CACHED", [])
            
        self.visited_urls.add(url)
        # Simulated web request
        if "error" in url:
            return CrawlResult(url, 404, "", [])
            
        # Simulated HTML parsing for links
        return CrawlResult(
            url=url, 
            status_code=200, 
            html_content="<html>...</html>", 
            links_found=[f"{url}/page1", f"{url}/page2"]
        )

def self_test() -> bool:
    crawler = WebCrawler()
    res1 = crawler.crawl_page("https://mit.edu")
    assert res1.status_code == 200
    assert len(res1.links_found) == 2
    
    res2 = crawler.crawl_page("https://error.com")
    assert res2.status_code == 404
    print("web_crawler: OK")
    return True

if __name__ == "__main__": self_test()
