import hashlib
import json
from .models import ResourceCandidate

def make_resource_id(candidate: ResourceCandidate) -> str:
    identity = {
        "title": candidate.title.strip().casefold(),
        "source": candidate.source.strip().casefold(),
        "url": candidate.source_url.strip(),
        "version": candidate.version.strip(),
    }
    digest = hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()
    return "res_" + digest[:20]
