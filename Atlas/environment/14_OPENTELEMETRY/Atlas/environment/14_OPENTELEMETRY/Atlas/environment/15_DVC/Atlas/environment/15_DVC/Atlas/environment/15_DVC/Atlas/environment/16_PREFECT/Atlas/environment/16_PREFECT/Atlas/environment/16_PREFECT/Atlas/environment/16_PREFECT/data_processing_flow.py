def run_data_processing_flow(source_dir: str = "Atlas/atlas_workspace/knowledge") -> dict[str, object]:
    return {
        "ai": "Atlas",
        "version": "v6.2.0",
        "flow": "data_processing_flow",
        "source_dir": source_dir,
        "status": "ready",
    }
