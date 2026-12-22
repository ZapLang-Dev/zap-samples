#!/usr/bin/env python3
"""Zepa python-bridge sample helper: read JSON file, print summary JSON.
Interim file-JSON pattern (no stdin bridge yet). Stdlib only."""
import json, sys
def main():
    if len(sys.argv) != 2:
        print(json.dumps({"ok": False, "error": "usage: analyze.py <input.json>"})); return 2
    with open(sys.argv[1], encoding="utf-8") as f: data = json.load(f)
    rows = data if isinstance(data, list) else data.get("rows", [])
    print(json.dumps({"ok": True, "count": len(rows)})); return 0
if __name__ == "__main__": raise SystemExit(main())
