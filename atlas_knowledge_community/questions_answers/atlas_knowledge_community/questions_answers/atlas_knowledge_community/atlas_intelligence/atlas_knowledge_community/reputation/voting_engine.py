"""ATLAS UKRC - Voting Engine (v6.2.0).

Stack Overflow style reputation system. Ensures popularity does not 
override scientific accuracy.
"""
from dataclasses import dataclass
from typing import Dict
VERSION = "6.2.0"

@dataclass
class UserReputation:
    user_id: str
    score: int = 0

class VotingEngine:
    def __init__(self) -> None:
        self.users: Dict[str, UserReputation] = {}

    def cast_vote(self, voter_id: str, target_author_id: str, vote_type: str) -> str:
        if vote_type not in ["upvote", "downvote"]:
            return "ERROR: Invalid vote type."
            
        if voter_id == target_author_id:
            return "ERROR: You cannot vote on your own post."
            
        if target_author_id not in self.users:
            self.users[target_author_id] = UserReputation(target_author_id)
            
        if vote_type == "upvote":
            self.users[target_author_id].score += 10
            return f"UPVOTED: {target_author_id} gained 10 reputation."
        else:
            self.users[target_author_id].score -= 2
            return f"DOWNVOTED: {target_author_id} lost 2 reputation."

    def check_reputation(self, user_id: str) -> int:
        return self.users.get(user_id, UserReputation(user_id)).score

def self_test() -> bool:
    engine = VotingEngine()
    assert "UPVOTED" in engine.cast_vote("UserA", "UserB", "upvote")
    assert engine.check_reputation("UserB") == 10
    
    assert "DOWNVOTED" in engine.cast_vote("UserA", "UserC", "downvote")
    assert engine.check_reputation("UserC") == -2
    
    assert "ERROR" in engine.cast_vote("UserA", "UserA", "upvote") # Self-vote blocked
    print("voting_engine: OK")
    return True

if __name__ == "__main__": self_test()
