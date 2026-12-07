"""DESI Infinity System - Viral Research Priority Engine (v6.2.0)."""
from __future__ import annotations
import logging
from dataclasses import dataclass
from typing import List

SYSTEM_NAME = "DESI_INFINITY"
VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ResearchTask:
    task_id: str
    description: str
    urgency: float # 0.0 to 1.0
    tractability: float # 0.0 to 1.0
    impact: float # 0.0 to 1.0

    def __post_init__(self) -> None:
        for val in (self.urgency, self.tractability, self.impact):
            if not (0.0 <= val <= 1.0):
                raise ValueError("Scores must be 0-1")

class PriorityEngine:
    def __init__(self) -> None:
        self._tasks: List[ResearchTask] = []

    def add(self, task: ResearchTask) -> None:
        self._tasks.append(task)

    def calculate_priority(self, task: ResearchTask, u_w: float = 0.4, t_w: float = 0.3, i_w: float = 0.3) -> float:
        score = (task.urgency * u_w) + (task.tractability * t_w) + (task.impact * i_w)
        return round(score, 4)

    def ranked_tasks(self) -> List[dict]:
        scored = [{"task": t, "score": self.calculate_priority(t)} for t in self._tasks]
        scored.sort(key=lambda x: x["score"], reverse=True)
        return scored

def self_test() -> bool:
    engine = PriorityEngine()
    engine.add(ResearchTask("T1", "Develop vaccine", 0.9, 0.8, 1.0)) # High priority
    engine.add(ResearchTask("T2", "Find obscure receptor", 0.2, 0.1, 0.3)) # Low priority
    
    ranked = engine.ranked_tasks()
    assert ranked[0]["task"].task_id == "T1"
    assert ranked[0]["score"] > ranked[1]["score"]
    assert engine.calculate_priority(engine._tasks[0]) > 0.8
    print("viral_research_priority_engine: OK")
    return True

if __name__ == "__main__":
    self_test()
