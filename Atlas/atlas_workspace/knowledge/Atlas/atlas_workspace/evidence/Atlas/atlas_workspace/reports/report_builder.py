from datetime import datetime, timezone


def build_report(title: str, findings: list[str]) -> dict[str, object]:
    return {
        "ai": "Atlas",
        "version": "v6.2.0",
        "title": title,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "count": len(findings),
        "findings": findings,
    }
