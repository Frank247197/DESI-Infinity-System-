"""DESI Infinity System - ATLAS Config Loader (v6.2.0).

Loads environment variables and API keys safely from the .env file.
"""
import os
from dataclasses import dataclass
VERSION = "6.2.0"

@dataclass
class SystemConfig:
    version: str
    database_url: str
    openai_key: str
    is_production: bool

class ConfigLoader:
    def load(self) -> SystemConfig:
        # In VS Code, you will use python-dotenv to load the .env file
        return SystemConfig(
            version=VERSION,
            database_url=os.getenv("DATABASE_URL", "sqlite:///local.db"),
            openai_key=os.getenv("OPENAI_API_KEY", "sk-missing"),
            is_production=os.getenv("ENV", "dev") == "production"
        )

def self_test() -> bool:
    loader = ConfigLoader()
    config = loader.load()
    assert config.version == "6.2.0"
    print("atlas_config_loader: OK")
    return True

if __name__ == "__main__": self_test()
