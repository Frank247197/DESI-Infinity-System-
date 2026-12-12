"""ATLAS UKRC - Discussion Manager (v6.2.0)."""
from dataclasses import dataclass, field
from typing import List
VERSION = "6.2.0"

@dataclass
class Comment:
    comment_id: str
    author_id: str
    text: str
    replies: List['Comment'] = field(default_factory=list)

class DiscussionThread:
    def __init__(self, thread_id: str, title: str) -> None:
        self.thread_id = thread_id
        self.title = title
        self.comments: List[Comment] = []

    def add_comment(self, comment: Comment) -> str:
        self.comments.append(comment)
        return f"COMMENT ADDED to '{self.title}'."

    def add_reply(self, parent_comment_id: str, reply: Comment) -> str:
        for c in self.comments:
            if c.comment_id == parent_comment_id:
                c.replies.append(reply)
                return f"REPLY ADDED to comment {parent_comment_id}."
        return "ERROR: Parent comment not found."

def self_test() -> bool:
    thread = DiscussionThread("T1", "Quantum Physics Debate")
    thread.add_comment(Comment("C1", "User1", "I think..."))
    assert "REPLY" in thread.add_reply("C1", Comment("C2", "User2", "I disagree..."))
    assert len(thread.comments[0].replies) == 1
    print("discussion_manager: OK")
    return True

if __name__ == "__main__": self_test()
