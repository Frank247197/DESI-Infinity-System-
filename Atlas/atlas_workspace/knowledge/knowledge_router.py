DOMAINS = ("scientific_knowledge", "medical_knowledge", "genetics", "biomedical_research")


def route_knowledge(domain: str, item: str) -> dict[str, object]:
    if domain not in DOMAINS:
        raise ValueError(f"Unknown domain: {domain}")
    return {"ai": "Atlas", "version": "v6.2.0", "domain": domain, "item": item}
