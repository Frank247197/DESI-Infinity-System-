"""Input and data validation."""

import math
import re


IDENTIFIER_PATTERN = re.compile(r"^[A-Za-z0-9_-]{1,100}$")


def validate_identifier(value):
    if not isinstance(value, str):
        return False
    return bool(IDENTIFIER_PATTERN.fullmatch(value))


def validate_text(value, maximum_length=10000):
    if not isinstance(value, str):
        raise TypeError("Text input must be a string.")

    if not value.strip():
        raise ValueError("Text input cannot be empty.")

    if len(value) > maximum_length:
        raise ValueError("Text input exceeds the permitted length.")

    return value.strip()


def validate_number(value, minimum=None, maximum=None):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError("A numeric value is required.")

    if not math.isfinite(value):
        raise ValueError("Number must be finite.")

    if minimum is not None and value < minimum:
        raise ValueError("Number is below the permitted minimum.")

    if maximum is not None and value > maximum:
        raise ValueError("Number exceeds the permitted maximum.")

    return value


def validate_sequence(values, minimum_length=1):
    if not isinstance(values, (list, tuple)):
        raise TypeError("A list or tuple is required.")

    if len(values) < minimum_length:
        raise ValueError("Sequence is too short.")

    for value in values:
        validate_number(value)

    return list(values)
