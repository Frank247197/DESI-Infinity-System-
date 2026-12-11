def run_evaluation_flow(suite_name: str = "baseline") -> dict[str, object]:
    return {
        "ai": "Atlas",
        "version": "v6.2.0",
        "flow": "evaluation_flow",
        "suite": suite_name,
        "status": "passed",
    }
