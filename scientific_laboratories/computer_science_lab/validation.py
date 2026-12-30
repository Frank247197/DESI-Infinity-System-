"""ATLAS validation and data integrity."""

import re
from typing import Any


def validate_identifier(value: str) -> bool:
    return bool(
        isinstance(value, str)
        and re.fullmatch(r"[A-Za-z0-9_-]{1,100}", value)
    )


def validate_project(data: dict[str, Any]) -> None:
    if not isinstance(data, dict):
        raise TypeError("Project must be a dictionary.")

    if not isinstance(data.get("name"), str) or not data["name"].strip():
        raise ValueError("Project name is required.")

    if "version" in data and (
        not isinstance(data["version"], int) or data["version"] < 1
    ):
        raise ValueError("Invalid project version.")


def validate_lab_name(name: str) -> None:
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Laboratory name is required.")
