SENSITIVE_FIELD_HINTS = {"patient_name", "date_of_birth", "medical_record_number",
                         "phone_number", "email", "address", "national_id"}

def detect_sensitive_metadata(metadata: dict) -> list[str]:
    return sorted(key for key in metadata if key.casefold() in SENSITIVE_FIELD_HINTS)

def assert_no_obvious_identifiers(metadata: dict) -> None:
    hits = detect_sensitive_metadata(metadata)
    if hits:
        raise ValueError("Potential personal identifiers in metadata: " + ", ".join(hits))
