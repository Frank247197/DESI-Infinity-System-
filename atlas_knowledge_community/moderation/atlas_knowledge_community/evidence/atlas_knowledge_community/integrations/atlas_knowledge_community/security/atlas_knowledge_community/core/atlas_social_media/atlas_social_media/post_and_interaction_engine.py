"""ATLAS Social Media - Post & Interaction Engine (v6.2.0).

Handles creating posts, liking, and commenting.
"""
from dataclasses import dataclass, field
from typing import List
VERSION = "6.2.0"

@dataclass
class Post:
    post_id: str
    author_id: str
    content: str
    likes: int = 0
    comments: List[str] = field(default_factory=list)

class PostEngine:
    def __init__(self) -> None:
        self.posts = {}

    def create_post(self, post: Post) -> str:
        if len(post.content) > 5000:
            return "ERROR: Post exceeds 5000 character limit."
        self.posts[post.post_id] = post
        return f"POSTED: {post.author_id} published a new post."

    def like_post(self, post_id: str) -> str:
        if post_id in self.posts:
            self.posts[post_id].likes += 1
            return f"LIKED: Post now has {self.posts[post_id].likes} likes."
        return "ERROR: Post not found."

    def add_comment(self, post_id: str, comment: str) -> str:
        if post_id in self.posts:
            self.posts[post_id].comments.append(comment)
            return "COMMENT ADDED."
        return "ERROR: Post not found."

def self_test() -> bool:
    engine = PostEngine()
    assert "POSTED" in engine.create_post(Post("P1", "UserA", "Hello ATLAS!"))
    assert "LIKED" in engine.like_post("P1")
    assert "COMMENT" in engine.add_comment("P1", "Great post!")
    print("post_and_interaction_engine: OK")
    return True

if __name__ == "__main__": self_test()
