
"""Input and data validation utilities."""

class DataValidator:
    @staticmethod
    def require_type(value, expected_type, field="value"):
        if not isinstance(value, expected_type):
            raise TypeError(
                f"{field} must be {expected_type}, "
                f"not {type(value).__name__}."
            )
        return value

    @staticmethod
    def require_non_empty_string(value, field="value"):
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{field} must be a non-empty string.")
        return value

    @staticmethod
    def require_range(value, minimum=None, maximum=None, field="value"):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError(f"{field} must be numeric.")

        if minimum is not None and value < minimum:
            raise ValueError(f"{field} is below the minimum {minimum}.")

        if maximum is not None and value > maximum:
            raise ValueError(f"{field} exceeds the maximum {maximum}.")

        return value

    @staticmethod
    def require_keys(data, required_keys):
        if not isinstance(data, dict):
            raise TypeError("Data must be a dictionary.")

        missing = set(required_keys) - data.keys()
        if missing:
            raise ValueError(f"Missing required keys: {sorted(missing)}")

        return data
