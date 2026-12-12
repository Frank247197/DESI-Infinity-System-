"""ATLAS UKRC - Community Manager (v6.2.0)."""
from dataclasses import dataclass, field
from typing import Dict, List
VERSION = "6.2.0"

@dataclass
class Community:
    community_id: str
    name: str
    description: str
    members: List[str] = field(default_factory=list)

class CommunityManager:
    def __init__(self) -> None:
        self.communities: Dict[str, Community] = {}

    def create_community(self, community: Community) -> str:
        if community.community_id in self.communities:
            return "ERROR: Community already exists."
        self.communities[community.community_id] = community
        return f"CREATED: {community.name}"

    def join_community(self, community_id: str, user_id: str) -> str:
        if community_id not in self.communities:
            return "ERROR: Community not found."
        if user_id not in self.communities[community_id].members:
            self.communities[community_id].members.append(user_id)
            return f"JOINED: {user_id} joined {self.communities[community_id].name}."
        return "ERROR: User already a member."

def self_test() -> bool:
    mgr = CommunityManager()
    mgr.create_community(Community("C1", "Physics Enthusiasts", "For physics lovers"))
    assert "JOINED" in mgr.join_community("C1", "User1")
    assert len(mgr.communities["C1"].members) == 1
    print("community_manager: OK")
    return True

if __name__ == "__main__": self_test()
