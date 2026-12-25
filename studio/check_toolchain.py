#!/usr/bin/env python3
"""Validate the studio's curated toolchain catalogue without installing tools."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "config" / "toolchain.json"

def main():
    data = json.loads(CATALOG.read_text(encoding="utf-8"))
    tools = data["tools"]
    ids = [x["id"] for x in tools]
    repos = [x["repo"].lower() for x in tools]
    assert len(tools) >= 20, f"Expected at least 20 tools, found {len(tools)}"
    assert len(ids) == len(set(ids)), "Duplicate tool IDs"
    assert len(repos) == len(set(repos)), "Duplicate repository entries"
    allowed = {"core", "optional", "experimental"}
    assert all(x["tier"] in allowed for x in tools), "Unknown tier"
    assert all(x["url"].startswith("https://github.com/") for x in tools), "Non-GitHub repo URL"
    assert all(x.get("task") and x.get("integration") for x in tools), "Missing task/status"
    print(f"Toolchain catalogue OK: {len(tools)} unique repositories")
    for tier in ("core", "optional", "experimental"):
        print(f"{tier}: {sum(x['tier'] == tier for x in tools)}")

if __name__ == "__main__":
    main()
