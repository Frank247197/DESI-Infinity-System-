TIERS = ("verified", "clinical", "experimental", "speculative")


def tag_evidence(tier: str, summary: str, approved_clinical: bool = False) -> dict[str, object]:
    if tier not in TIERS:
        raise ValueError(f"Invalid tier: {tier}")
    if tier == "clinical" and not approved_clinical:
        tier = "experimental"
    return {"ai": "Atlas", "version": "v6.2.0", "tier": tier, "summary": summary}
