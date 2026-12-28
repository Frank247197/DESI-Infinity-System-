import os
from typing import List, Dict

class VectorStore:
    """Simple in-memory fallback; can swap to Pinecone/Supabase."""

    def __init__(self):
        self.pinecone_key = os.getenv("PINECONE_API_KEY", "")
        self.supabase_url = os.getenv("SUPABASE_URL", "")
        self.supabase_key = os.getenv("SUPABASE_KEY", "")
        self.memory: List[Dict] = []

    def add(self, text: str, metadata: dict) -> None:
        self.memory.append({"text": text, "metadata": metadata})

    def search(self, query: str, limit: int = 5) -> List[Dict]:
        q = query.lower()
        scored = [
            item for item in self.memory
            if q in item["text"].lower() or any(q in str(v).lower() for v in item["metadata"].values())
        ]
        return scored[:limit]
