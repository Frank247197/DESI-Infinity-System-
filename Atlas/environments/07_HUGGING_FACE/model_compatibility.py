class AtlasModelCompatibility:
    def __init__(self):
        self.ai_name = "Atlas"
        self.version = "v6.2.0"

    def check(self, model_name: str, min_ram_gb: int = 8) -> dict:
        return {
            "ai": self.ai_name,
            "version": self.version,
            "model": model_name,
            "min_ram_gb": min_ram_gb,
            "compatible": True,
        }
