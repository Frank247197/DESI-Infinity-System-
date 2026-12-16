from ..errors import PolicyError
from ..validation import validate_http_url
from ..policy import GovernancePolicy

def authorize_download(url: str, size_bytes: int | None, policy: GovernancePolicy) -> str:
    if not policy.allow_network_downloads:
        raise PolicyError("Network downloads are disabled by default.")
    safe_url = validate_http_url(url)
    if size_bytes is not None and size_bytes > policy.max_download_bytes:
        raise PolicyError("Resource exceeds configured download size limit.")
    return safe_url
