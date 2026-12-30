
"""Matches project requirements to laboratory capabilities."""

class CapabilityMatcher:
    def __init__(self, laboratory_registry):
        self.laboratories = laboratory_registry

    def match(
        self,
        required_capabilities: list[str],
        exclude: set[str] | None = None,
    ) -> list[dict]:
        excluded = exclude or set()
        required = set(required_capabilities)
        matches = []

        for laboratory in self.laboratories.list_laboratories():
            if not laboratory.active:
                continue

            if laboratory.laboratory_id in excluded:
                continue

            available = set(laboratory.capabilities)
            matched = sorted(required & available)
            missing = sorted(required - available)

            matches.append({
                "laboratory_id": laboratory.laboratory_id,
                "name": laboratory.name,
                "matched_capabilities": matched,
                "missing_capabilities": missing,
                "match_ratio": (
                    len(matched) / len(required) if required else 1.0
                ),
                "fully_compatible": not missing,
            })

        return sorted(
            matches,
            key=lambda item: (
                not item["fully_compatible"],
                -item["match_ratio"],
                item["name"],
            ),
        )

    def best_match(
        self,
        required_capabilities: list[str],
        exclude: set[str] | None = None,
    ) -> dict | None:
        results = self.match(required_capabilities, exclude)
        return next(
            (item for item in results if item["fully_compatible"]),
            None,
        )
