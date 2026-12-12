"""DESI Infinity System - ATLAS RAG Pipeline (v6.2.0).

Connects the Vector Memory to the AI so the AI can answer questions
using the specific documents and books in the ATLAS Universal Library.
"""
from dataclasses import dataclass
from typing import List
from atlas_core.vector_memory import VectorMemory
VERSION = "6.2.0"

@dataclass
class RAGResponse:
    answer: str
    sources_used: List[str]

class RAGPipeline:
    def __init__(self, memory: VectorMemory) -> None:
        self.memory = memory

    def generate_response(self, user_query: str, query_embedding: List[float]) -> RAGResponse:
        # 1. Retrieve context from vector memory
        context_docs = self.memory.semantic_recall(query_embedding, top_k=3)
        
        if not context_docs:
            return RAGResponse("I don't have enough context to answer that.", [])
            
        # 2. In production, this context is injected into the LLM Prompt.
        # For this simulation, we just format the retrieved context.
        formatted_answer = f"Based on ATLAS memory: {context_docs[0]}"
        
        return RAGResponse(answer=formatted_answer, sources_used=context_docs)

def self_test() -> bool:
    memory = VectorMemory()
    memory.save_memory("M1", "The capital of France is Paris.", [0.9, 0.9, 0.0])
    
    rag = RAGPipeline(memory)
    response = rag.generate_response("What is the capital of France?", [0.8, 0.8, 0.0])
    
    assert "Paris" in response.answer
    assert len(response.sources_used) == 1
    
    print("rag_pipeline: OK")
    return True

if __name__ == "__main__": self_test()
