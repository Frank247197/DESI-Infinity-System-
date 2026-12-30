
"""Detects conflicting project updates without silently overwriting data."""

from copy import deepcopy


class ConflictResolver:
    @staticmethod
    def compare(base: dict, local: dict, incoming: dict) -> dict:
        conflicts = []
        merged = deepcopy(base)

        keys = set(base) | set(local) | set(incoming)

        for key in keys:
            original = base.get(key)
            left = local.get(key)
            right = incoming.get(key)

            local_changed = left != original
            incoming_changed = right != original

            if local_changed and incoming_changed and left != right:
                conflicts.append({
                    "field": key,
                    "base": original,
                    "local": left,
                    "incoming": right,
                })
            elif local_changed:
                if key in local:
                    merged[key] = deepcopy(left)
                else:
                    merged.pop(key, None)
            elif incoming_changed:
                if key in incoming:
                    merged[key] = deepcopy(right)
                else:
                    merged.pop(key, None)

        return {
            "success": not conflicts,
            "merged": merged if not conflicts else None,
            "conflicts": conflicts,
        }

    @staticmethod
    def resolve(
        local: dict,
        incoming: dict,
        decisions: dict,
    ) -> dict:
        result = deepcopy(local)

        for field, choice in decisions.items():
            if choice == "local":
                continue
            if choice == "incoming":
                if field in incoming:
                    result[field] = deepcopy(incoming[field])
                else:
                    result.pop(field, None)
            else:
                raise ValueError(
                    f"Invalid resolution for field: {field}"
                )

        return result
