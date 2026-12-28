
"""Controlled JSON serialization for ATLAS data."""

import json


class DataSerializer:
    @staticmethod
    def encode(data, *, pretty=False):
        return json.dumps(
            data,
            ensure_ascii=False,
            indent=2 if pretty else None,
            allow_nan=False,
            sort_keys=True,
        )

    @staticmethod
    def decode(payload):
        if not isinstance(payload, str):
            raise TypeError("Serialized payload must be a string.")

        return json.loads(payload)

    @staticmethod
    def encode_bytes(data):
        return DataSerializer.encode(data).encode("utf-8")

    @staticmethod
    def decode_bytes(payload):
        if not isinstance(payload, bytes):
            raise TypeError("Payload must be bytes.")

        return DataSerializer.decode(payload.decode("utf-8"))
