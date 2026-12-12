"""ATLAS Social Media - Social Graph Engine (v6.2.0).

Handles the Follow/Following relationships between users.
"""
from dataclasses import dataclass, field
from typing import Dict, Set
VERSION = "6.2.0"

class SocialGraph:
    def __init__(self) -> None:
        self.followers: Dict[str, Set[str]] = {} # User -> Set of followers
        self.following: Dict[str, Set[str]] = {} # User -> Set of people they follow

    def follow_user(self, follower_id: str, target_id: str) -> str:
        if follower_id == target_id:
            return "ERROR: You cannot follow yourself."
            
        self.following.setdefault(follower_id, set()).add(target_id)
        self.followers.setdefault(target_id, set()).add(follower_id)
        
        return f"SUCCESS: {follower_id} is now following {target_id}."

    def get_follower_count(self, user_id: str) -> int:
        return len(self.followers.get(user_id, set()))

def self_test() -> bool:
    graph = SocialGraph()
    assert "SUCCESS" in graph.follow_user("UserA", "UserB")
    assert "SUCCESS" in graph.follow_user("UserC", "UserB")
    
    assert graph.get_follower_count("UserB") == 2
    assert "ERROR" in graph.follow_user("UserA", "UserA")
    print("social_graph_engine: OK")
    return True

if __name__ == "__main__": self_test()
