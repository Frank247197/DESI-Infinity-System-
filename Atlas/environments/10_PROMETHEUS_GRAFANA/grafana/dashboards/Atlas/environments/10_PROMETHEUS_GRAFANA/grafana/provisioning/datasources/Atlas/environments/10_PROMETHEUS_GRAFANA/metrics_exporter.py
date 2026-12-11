class AtlasMetricsExporter:
    def __init__(self):
        self.ai_name = "Atlas"
        self.version = "v6.2.0"
        self.counters: dict[str, int] = {}

    def inc(self, metric: str, amount: int = 1) -> int:
        self.counters[metric] = self.counters.get(metric, 0) + amount
        return self.counters[metric]
