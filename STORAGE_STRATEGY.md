# Storage strategy

## GitHub
Store source code, tests, schemas, small metadata manifests and documentation.

## Local storage
Use for active development datasets that are legally permitted and appropriately protected.
Keep private or sensitive data out of the repository.

## Cloud/object storage
Use for large model weights and large public datasets when licensing permits. Use access
controls, versioning, checksums, lifecycle policies and backups. Record object identifiers
in the catalogue; do not place credentials in manifests.

## Scaling
A million catalogue entries is not a reason to create a million source files. Store records
in a database or indexed object catalogue when JSON manifests become too large. Measure
actual growth before introducing distributed infrastructure.
