class PlotSpecBuilder:
    def __init__(self):
        self.system_name = "DESI∞ INFINITY SYSTEM"
        self.intelligence = "ATLAS Medical Intelligence"
        self.version = "V6.2.0"

    def build_scatter_spec(
        self,
        title: str,
        x_label: str,
        y_label: str,
        x_values: list[float],
        y_values: list[float],
    ) -> dict[str, object]:
        return {
            "system": self.system_name,
            "intelligence": self.intelligence,
            "version": self.version,
            "chart_type": "scatter",
            "title": title,
            "axes": {"x": x_label, "y": y_label},
            "points": [{"x": x, "y": y} for x, y in zip(x_values, y_values)],
            "research_visualization": True,
        }
