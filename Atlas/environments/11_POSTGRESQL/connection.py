import os


class AtlasPostgresConnection:
    def __init__(self):
        self.ai_name = "Atlas"
        self.version = "v6.2.0"
        self.host = os.getenv("POSTGRES_HOST", "localhost")
        self.port = int(os.getenv("POSTGRES_PORT", "5432"))

    def info(self) -> dict[str, object]:
        return {
            "ai": self.ai_name,
            "version": self.version,
            "host": self.host,
            "port": self.port,
        }
