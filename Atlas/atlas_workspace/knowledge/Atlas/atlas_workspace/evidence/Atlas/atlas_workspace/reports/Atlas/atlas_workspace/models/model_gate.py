def select_model(model_name: str, allow_experimental: bool = False) -> dict[str, object]:
    bucket = "experimental_models" if allow_experimental else "approved_models"
    return {
        "ai": "Atlas",
        "version": "v6.2.0",
        "model": model_name,
        "bucket": bucket,
    }
