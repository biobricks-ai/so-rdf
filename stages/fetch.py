"""Acquire the authoritative Sequence Ontology OWL distribution."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
URL = "https://purl.obolibrary.org/obo/so.owl"


def fetch() -> dict:
    request = Request(URL, headers={"User-Agent": "biobricks-ai/so-rdf"})
    with urlopen(request, timeout=120) as response:
        content = response.read()
        final_url = response.url
        headers = dict(response.headers.items())
    if b"http://purl.obolibrary.org/obo/SO_" not in content:
        raise ValueError("Downloaded document is not the Sequence Ontology")
    output = ROOT / "upstream"
    output.mkdir(exist_ok=True)
    (output / "so.owl").write_bytes(content)
    report = {
        "requested_url": URL,
        "resolved_url": final_url,
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "sha256": hashlib.sha256(content).hexdigest(),
        "bytes": len(content),
        "etag": headers.get("ETag"),
        "last_modified": headers.get("Last-Modified"),
    }
    (output / "acquisition.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n"
    )
    return report


if __name__ == "__main__":
    fetch()
