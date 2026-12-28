#!/usr/bin/env bash
# Publish index.json after add.py: push it, then copy it to the heat pump's latest release, because the first customers
# have that release's index.json in their Zigbee2MQTT config. Every new heat pump release must attach this file too.
set -euo pipefail
cd "$(dirname "$0")"
HP=lagomcontrol/esphome_zigbee_heatpump_module
python3 -m json.tool index.json > /dev/null
git add index.json
git diff --cached --quiet || git commit -m "Update index: $(python3 -c 'import json; print(", ".join(e["otaHeaderString"].rstrip("\0") for e in json.load(open("index.json"))))')"
git push
tag=$(gh release view --repo "$HP" --json tagName --jq .tagName)
gh release upload "$tag" index.json --clobber --repo "$HP"
curl -sfL "https://github.com/$HP/releases/latest/download/index.json" | cmp - index.json && echo "old address OK"
curl -sfL "https://raw.githubusercontent.com/lagomcontrol/zigbee-ota/main/index.json" | cmp - index.json && echo "new address OK" \
  || echo "new address not updated yet: GitHub caches it for about 5 minutes"
