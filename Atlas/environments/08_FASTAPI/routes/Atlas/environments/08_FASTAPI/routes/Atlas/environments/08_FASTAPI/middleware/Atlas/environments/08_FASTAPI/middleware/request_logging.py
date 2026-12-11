def format_request_log(method: str, path: str) -> dict[str, str]:
    return {"ai": "Atlas", "version": "v6.2.0", "method": method, "path": path}
