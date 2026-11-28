"""Offline candidate registry. Never executes or installs external content."""
import json
import re
from urllib.parse import urlsplit

def assess(candidate):
    url = urlsplit(candidate["source"])
    if url.scheme != "https" or not url.hostname or url.username or url.password:
        raise ValueError("Invalid source")
    if not re.fullmatch(r"[0-9a-f]{40}", candidate["revision"]):
        raise ValueError("Pinned Git commit required")
    license_id = candidate.get("license", "UNKNOWN")
    permissions = candidate.get("permissions", [])
    if not isinstance(permissions, list) or not all(isinstance(p, str) for p in permissions):
        raise ValueError("Invalid permissions")
    return {"source": candidate["source"], "revision": candidate["revision"],
            "license": license_id, "permissions": permissions,
            "status": "quarantine", "review_required": True,
            "flags": (["license_review"] if license_id == "UNKNOWN" else []) +
                     (["permission_review"] if permissions else [])}

if __name__ == "__main__":
    import sys
    print(json.dumps(assess(json.load(sys.stdin)), indent=2))
