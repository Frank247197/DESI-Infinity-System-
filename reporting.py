from .analytics import inventory_summary

def render_inventory_report(records) -> str:
    summary = inventory_summary(records)
    lines = ["# DESI∞ Resource Inventory", "",
             f"- Total resources: {summary['total']}",
             f"- Verified checksums: {summary['known_checksums']}",
             f"- Total bytes tracked: {summary['total_bytes']}", "",
             "## By category"]
    lines.extend(f"- {key}: {value}" for key, value in sorted(summary["by_kind"].items()))
    lines.extend(["", "## Review status"])
    lines.extend(f"- {key}: {value}" for key, value in sorted(summary["by_status"].items()))
    return "\n".join(lines)
