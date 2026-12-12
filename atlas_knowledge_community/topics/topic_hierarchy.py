"""ATLAS UKRC - Topic Hierarchy (v6.2.0)."""
from dataclasses import dataclass, field
from typing import Dict, List
VERSION = "6.2.0"

@dataclass
class Topic:
    topic_id: str
    name: str
    parent_id: str = ""

class TopicHierarchy:
    def __init__(self) -> None:
        self.topics: Dict[str, Topic] = {}

    def add_topic(self, topic: Topic) -> str:
        if topic.topic_id in self.topics:
            return "ERROR: Topic already exists."
        self.topics[topic.topic_id] = topic
        return f"ADDED: Topic '{topic.name}'."

    def get_subtopics(self, parent_id: str) -> List[Topic]:
        return [t for t in self.topics.values() if t.parent_id == parent_id]

def self_test() -> bool:
    hierarchy = TopicHierarchy()
    hierarchy.add_topic(Topic("T1", "Science"))
    hierarchy.add_topic(Topic("T2", "Physics", "T1"))
    hierarchy.add_topic(Topic("T3", "Chemistry", "T1"))
    
    subtopics = hierarchy.get_subtopics("T1")
    assert len(subtopics) == 2
    print("topic_hierarchy: OK")
    return True

if __name__ == "__main__": self_test()
