"""DESI Infinity System - ATLAS Core Discovery & Learning Loop (v6.2.0).

This file represents the central learning cycle of ATLAS:
1. DISCOVERY: Scans for new scientific research (Simulated PubMed/GISAID fetch).
2. LEARNING: Evaluates the evidence and updates the internal Knowledge Base.
3. PRESENTATION: Formats the new knowledge into a clear, cited response for the user.
"""
from dataclasses import dataclass, field
from typing import List, Dict
import logging

VERSION = "6.2.0"
logger = logging.getLogger(__name__)

@dataclass
class ResearchPaper:
    paper_id: str
    title: str
    finding: str
    evidence_score: float # 0.0 to 1.0 (1.0 = High confidence RCT)

@dataclass
class ATLASKnowledgeBase:
    established_facts: Dict[str, str] = field(default_factory=dict)

    def add_fact(self, topic: str, fact: str) -> None:
        self.established_facts[topic.lower()] = fact

class ATLASDiscoveryLearningEngine:
    def __init__(self) -> None:
        self.kb = ATLASKnowledgeBase()
        self.learning_threshold = 0.80 # ATLAS only learns if evidence > 80%
        self.discovered_papers: List[ResearchPaper] = []

    def discover_new_research(self, topic: str, papers: List[ResearchPaper]) -> None:
        """Simulates the AI scanning PubMed for new papers on a topic."""
        logger.info(f"ATLAS is scanning for new research on: {topic}")
        self.discovered_papers.extend(papers)

    def learn_from_discovery(self) -> List[str]:
        """Evaluates papers and permanently learns high-quality facts."""
        learned_topics = []
        for paper in self.discovered_papers:
            if paper.evidence_score >= self.learning_threshold:
                # ATLAS learns the fact
                self.kb.add_fact(paper.title, paper.finding)
                learned_topics.append(paper.title)
                logger.info(f"LEARNED: {paper.title} (Score: {paper.evidence_score})")
            else:
                logger.warning(f"REJECTED: {paper.title} (Low evidence score: {paper.evidence_score})")
        return learned_topics

    def present_finding(self, topic: str) -> str:
        """Presents the learned knowledge to the user, complete with citations."""
        topic_key = topic.lower()
        # Search for a learned fact that matches the topic
        for learned_title, fact in self.kb.established_facts.items():
            if topic_key in learned_title:
                return (f"ATLAS Research Report on '{topic}':\n"
                        f"Based on recently verified evidence, ATLAS has learned:\n"
                        f"-> {fact}\n"
                        f"Source Citation: {learned_title}")
        
        return f"ATLAS has not yet discovered high-confidence evidence on '{topic}'."

def self_test() -> bool:
    atlas = ATLASDiscoveryLearningEngine()
    
    # 1. Simulate Discovery (Fetching from databases)
    mock_papers = [
        ResearchPaper("P1", "Robotic surgery for prostate cancer", "Reduces blood loss by 40%.", 0.95),
        ResearchPaper("P2", "Herbal tea for cancer", "Cures cancer instantly (fake news).", 0.20) # Should be rejected
    ]
    atlas.discover_new_research("prostate cancer", mock_papers)
    
    # 2. Learning Phase
    learned = atlas.learn_from_discovery()
    assert len(learned) == 1 # Only P1 should be learned
    assert "Robotic surgery" in learned[0]
    
    # 3. Presentation Phase
    report = atlas.present_finding("prostate cancer")
    assert "Reduces blood loss by 40%" in report
    assert "Source Citation" in report
    
    # Test asking about the rejected topic
    fake_report = atlas.present_finding("herbal tea")
    assert "high-confidence evidence" in fake_report
    
    print("atlas_core_discovery_learning_loop: OK")
    return True

if __name__ == "__main__":
    self_test()
