class AtlasTelemetryMetrics:
    def __init__(self):
        self.ai_name = "Atlas"
        self.version = "v6.2.0"
        self.records: list[dict] = []

    def record(self, name: str, value: float) -> None:
        self.records.append({"version": self.version, "name": name, "value": value})
