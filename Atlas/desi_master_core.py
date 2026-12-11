AI_NAME = "Atlas"
VERSION = "v6.2.0"


class AtlasCore:
    def __init__(self, version: str = VERSION):
        self.ai_name = AI_NAME
        self.version = version
        self.services: dict[str, object] = {}

    def register(self, name: str, service: object) -> None:
        self.services[name] = service

    def status(self) -> dict[str, object]:
        return {
            "ai": self.ai_name,
            "version": self.version,
            "services": list(self.services.keys()),
        }
