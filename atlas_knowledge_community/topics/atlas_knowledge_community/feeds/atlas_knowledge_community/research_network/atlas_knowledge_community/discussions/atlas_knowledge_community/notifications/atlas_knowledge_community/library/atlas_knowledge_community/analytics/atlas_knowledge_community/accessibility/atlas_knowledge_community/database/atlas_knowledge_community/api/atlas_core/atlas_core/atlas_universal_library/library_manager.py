"""DESI Infinity System - Universal Library Manager (v6.2.0).

Allows users to upload and retrieve books from the ATLAS Library.
"""
from dataclasses import dataclass, field
from typing import Dict, List
VERSION = "6.2.0"

@dataclass
class Book:
    book_id: str
    title: str
    author: str
    is_public: bool = True
    ingested_by_atlas: bool = False

class UniversalLibrary:
    def __init__(self) -> None:
        self.books: Dict[str, Book] = {}

    def upload_book(self, book: Book) -> str:
        if book.book_id in self.books:
            return "ERROR: Book already exists in the library."
            
        self.books[book.book_id] = book
        return f"UPLOADED: '{book.title}' by {book.author}."

    def search_library(self, query: str) -> List[Book]:
        q = query.lower()
        return [b for b in self.books.values() if q in b.title.lower() or q in b.author.lower()]

def self_test() -> bool:
    lib = UniversalLibrary()
    lib.upload_book(Book("B1", "A Brief History of Time", "Stephen Hawking"))
    lib.upload_book(Book("B2", "The Selfish Gene", "Richard Dawkins"))
    
    assert "UPLOADED" in lib.upload_book(Book("B3", "Cosmos", "Carl Sagan"))
    assert len(lib.search_library("hawking")) == 1
    assert len(lib.search_library("the")) == 1
    print("library_manager: OK")
    return True

if __name__ == "__main__": self_test()
