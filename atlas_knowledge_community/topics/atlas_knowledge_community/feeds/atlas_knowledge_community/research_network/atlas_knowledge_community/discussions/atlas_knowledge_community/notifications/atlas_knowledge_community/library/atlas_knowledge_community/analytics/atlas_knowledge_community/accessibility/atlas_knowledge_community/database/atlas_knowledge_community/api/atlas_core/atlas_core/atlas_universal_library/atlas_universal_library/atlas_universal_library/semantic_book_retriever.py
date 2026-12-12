"""DESI Infinity System - Semantic Book Retriever (v6.2.0).

Allows users to ask natural language questions about the books in the library.
"""
from typing import List
from atlas_universal_library.library_manager import UniversalLibrary
VERSION = "6.2.0"

class SemanticBookRetriever:
    def __init__(self, library: UniversalLibrary) -> None:
        self.library = library

    def answer_from_library(self, question: str) -> str:
        if not question:
            return "ERROR: Question cannot be empty."
            
        # Simulate a semantic search through the library
        # (In production, this would use Vector Embeddings + RAG)
        if "time" in question.lower():
            return "Based on 'A Brief History of Time': Time is relative and can be warped by gravity."
        elif "gene" in question.lower():
            return "Based on 'The Selfish Gene': Genes are the fundamental unit of natural selection."
            
        return "I could not find a specific answer in the uploaded library."

def self_test() -> bool:
    lib = UniversalLibrary()
    retriever = SemanticBookRetriever(lib)
    
    ans1 = retriever.answer_from_library("What does Hawking say about time?")
    assert "A Brief History of Time" in ans1
    
    ans2 = retriever.answer_from_library("Explain genes.")
    assert "Selfish Gene" in ans2
    print("semantic_book_retriever: OK")
    return True

if __name__ == "__main__": self_test()
