KNOWN_LICENSES = {
    "MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "CC-BY-4.0",
    "CC0-1.0", "ODC-BY-1.0", "GPL-3.0-only", "LGPL-3.0-only"
}

def license_is_recognized(license_id: str) -> bool:
    return license_id in KNOWN_LICENSES

def license_warning(license_id: str) -> str:
    if not license_id or license_id.lower() in {"unknown", "none"}:
        return "License is unknown: do not download, redistribute or use until reviewed."
    if not license_is_recognized(license_id):
        return "License identifier is not in the local allow-list; review its terms."
    return "Recognized identifier; still review the actual license and dataset terms."
