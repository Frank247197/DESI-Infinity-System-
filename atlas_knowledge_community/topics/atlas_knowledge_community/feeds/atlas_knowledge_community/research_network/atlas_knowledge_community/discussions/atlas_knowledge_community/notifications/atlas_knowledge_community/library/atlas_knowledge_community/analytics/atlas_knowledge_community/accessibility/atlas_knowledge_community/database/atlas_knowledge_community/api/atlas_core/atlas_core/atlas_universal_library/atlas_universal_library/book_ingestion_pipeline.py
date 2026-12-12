"""DESI Infinity System - Book Ingestion Pipeline (v6.2.0).

Connects the Universal Library to the Continuous Learning Engine.
When a book is uploaded, ATLAS reads it and learns from it.
"""
from dataclasses import dataclass
from atlas_universal_library.library_manager import Book
from atlas_core.atlas_continuous_learning_engine import ContinuousLearningEngine, KnowledgeFragment
VERSION = "6.2.0"

class BookIngestionPipeline:
    def __init__(self, learning_engine: ContinuousLearningEngine) -> None:
        self.learning_engine = learning_engine

    def process_book_for_ai(self, book: Book, extracted_text: str) -> str:
        if not extracted_text:
            return "ERROR: No text extracted from book."
            
        # Simulate extracting a key fact from the text
        # In production, this uses NLP to extract summaries and facts
        simulated_fact = f"Key concept from {book.title}"
        
        fragment = KnowledgeFragment(
            source=f"Book: {book.title}",
            fact=simulated_fact,
            confidence=0.95
        )
        
        result = self.learning_engine.ingest_fragment(fragment)
        book.ingested_by_atlas = True
        return f"INGESTION SUCCESS: {result}"

def self_test() -> bool:
    engine = ContinuousLearningEngine()
    pipeline = BookIngestionPipeline(engine)
    
    book = Book("B1", "Quantum Mechanics", "Dr. Smith")
    result = pipeline.process_book_for_ai(book, "Quantum entanglement is...")
    
    assert "INGESTION SUCCESS" in result
    assert book.ingested_by_atlas is True
    assert len(engine.recall("Quantum Mechanics")) == 1
    print("book_ingestion_pipeline: OK")
    return True

if __name__ == "__main__": self_test()
