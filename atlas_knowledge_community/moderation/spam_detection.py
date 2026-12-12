"""ATLAS UKRC - Spam Detection (v6.2.0)."""
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class Post:
    post_id: str
    content: str
    links: List[str]

class SpamDetector:
    def is_spam(self, post: Post) -> bool:
        # Heuristics
        if len(post.links) > 5:
            return True
        if "buy now" in post.content.lower() or "click here" in post.content.lower():
            return True
        return False

def self_test() -> bool:
    detector = SpamDetector()
    spam = Post("P1", "Buy now to get rich!", ["link1", "link2"])
    assert detector.is_spam(spam) is True
    
    good = Post("P2", "Here is a research paper on physics.", [])
    assert detector.is_spam(good) is False
    print("spam_detection: OK")
    return True

if __name__ == "__main__": self_test()
