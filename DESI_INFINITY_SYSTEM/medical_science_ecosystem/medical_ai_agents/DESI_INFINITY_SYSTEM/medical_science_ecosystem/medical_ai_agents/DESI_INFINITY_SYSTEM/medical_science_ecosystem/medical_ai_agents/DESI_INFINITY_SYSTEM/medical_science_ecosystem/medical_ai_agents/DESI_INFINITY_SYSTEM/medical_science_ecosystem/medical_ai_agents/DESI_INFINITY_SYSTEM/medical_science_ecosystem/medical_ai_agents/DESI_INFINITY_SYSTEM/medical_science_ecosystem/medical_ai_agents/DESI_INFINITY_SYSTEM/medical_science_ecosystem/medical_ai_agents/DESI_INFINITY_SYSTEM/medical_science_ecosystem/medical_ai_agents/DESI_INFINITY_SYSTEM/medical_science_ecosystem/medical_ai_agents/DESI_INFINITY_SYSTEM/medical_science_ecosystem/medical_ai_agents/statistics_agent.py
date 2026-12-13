class StatisticsAgent:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"
        self.agent_name = "statistics_agent"

    def summarize_metrics(self, metric_name: str, values: list[float], citations: list[str]) -> dict[str, object]:
        count = len(values)
        mean_val = (sum(values) / count) if count > 0 else 0.0
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "agent": self.agent_name,
            "metric_name": metric_name,
            "count": count,
            "mean": mean_val,
            "citations": citations,
            "research_only": True,
        }
