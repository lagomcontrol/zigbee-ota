#!/usr/bin/env python3
"""Add or update a product in the shared OTA index.

    ./add.py <index.json from a product's build, or its https:// URL> [--no-check]

Downloads the .ota file it points at and checks size and hash first: a bad entry breaks updates for customers.
"""

import hashlib
import json
from pathlib import Path
import sys
import urllib.request

INDEX = Path(__file__).resolve().parent / "index.json"


def get(url):
    with urllib.request.urlopen(url, timeout=40) as r:
        return r.read()


def main():
    args = [a for a in sys.argv[1:] if a != "--no-check"]
    if len(args) != 1:
        raise SystemExit(__doc__)
    new = json.loads(get(args[0]) if args[0].startswith("https://") else Path(args[0]).read_bytes())
    index = json.loads(INDEX.read_text()) if INDEX.exists() else []
    for entry in new:
        if "--no-check" not in sys.argv:
            data = get(entry["url"])
            if len(data) != entry["fileSize"] or hashlib.sha512(data).hexdigest() != entry["sha512"]:
                raise SystemExit(f"{entry['url']} does not match its index entry")
        key = (entry["manufacturerCode"], entry["imageType"])
        old = [e for e in index if (e["manufacturerCode"], e["imageType"]) == key]
        if any(e["modelId"] != entry["modelId"] for e in old):
            raise SystemExit(f"Image type {key[1]:#06x} already belongs to {old[0]['modelId']}")
        if any(e["fileVersion"] > entry["fileVersion"] for e in old):
            raise SystemExit(f"{entry['modelId']}: the index already has a newer version")
        index = [e for e in index if e not in old] + [entry]
        print(entry["otaHeaderString"].rstrip("\0"))
    index.sort(key=lambda e: e["modelId"])
    INDEX.write_text(json.dumps(index, indent=2) + "\n")


if __name__ == "__main__":
    main()
