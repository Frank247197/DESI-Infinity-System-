class AtlasTracer:
    def __init__(self, service_name: str = "atlas-service"):
        self.ai_name = "Atlas"
        self.version = "v6.2.0"
        self.service_name = service_name

    def span_meta(self, name: str) -> dict[str, str]:
        return {
            "ai": self.ai_name,
            "version": self.version,
            "service": self.service_name,
            "span": name,
        }
