# Architecture

The centre separates metadata management from content storage.

1. Discovery providers return candidate metadata.
2. The ingestion pipeline registers candidates as `needs_review`.
3. Review and licensing checks determine whether a resource may be used.
4. Integrity utilities calculate SHA-256 checksums for local files.
5. Storage records file location, size and checksum.
6. Retrieval exposes approved metadata to ATLAS.
7. Audit logs record important user actions.

No provider is allowed to silently download or approve content.
