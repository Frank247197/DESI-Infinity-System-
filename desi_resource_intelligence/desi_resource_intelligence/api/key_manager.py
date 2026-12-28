import os

class KeyManager:
    """Loads API keys from environment variables only."""

    def __init__(self):
        self.keys = {
            "GEMINI_API_KEY": os.getenv("GEMINI_API_KEY", ""),
            "GROQ_API_KEY": os.getenv("GROQ_API_KEY", ""),
            "OPENROUTER_API_KEY": os.getenv("OPENROUTER_API_KEY", ""),
            "COHERE_API_KEY": os.getenv("COHERE_API_KEY", ""),
            "MISTRAL_API_KEY": os.getenv("MISTRAL_API_KEY", ""),
            "PUBMED_API_KEY": os.getenv("PUBMED_API_KEY", ""),
            "OPENALEX_API_KEY": os.getenv("OPENALEX_API_KEY", ""),
            "SEMANTIC_SCHOLAR_API_KEY": os.getenv("SEMANTIC_SCHOLAR_API_KEY", ""),
            "CORE_API_KEY": os.getenv("CORE_API_KEY", ""),
            "CROSSREF_API_KEY": os.getenv("CROSSREF_API_KEY", ""),
            "SUPABASE_URL": os.getenv("SUPABASE_URL", ""),
            "SUPABASE_KEY": os.getenv("SUPABASE_KEY", ""),
            "PINECONE_API_KEY": os.getenv("PINECONE_API_KEY", ""),
        }

    def get(self, name: str) -> str:
        key = self.keys.get(name, "")
        if not key:
            raise RuntimeError(f"Missing environment variable: {name}")
        return key

    def has(self, name: str) -> bool:
        return bool(self.keys.get(name, ""))
