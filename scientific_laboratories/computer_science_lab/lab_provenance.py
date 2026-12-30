"""Content fingerprints and research provenance records."""

import hashlib
import json
from datetime import datetime, timezone


def content_hash(content):
    if isinstance(content, str):
        content = content.encode("utf-8")

    if not isinstance(content, bytes):
        raise TypeError("Content must be text or bytes.")

    return hashlib.sha256(content).hexdigest()


def create_provenance_record(
    component,
    operation,
    input_data,
    output_data,
):
    record = {
        "component": component,
        "operation": operation,
        "input_hash": content_hash(
            json.dumps(input_data, sort_keys=True, default=str)
        ),
        "output_hash": content_hash(
            json.dumps(output_data, sort_keys=True, default=str)
        ),
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    return record
