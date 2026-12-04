#!/usr/bin/env python3
"""Refresh pinned 40-char commit SHAs in .grok-plugin/marketplace.json from git ls-remote."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path


def resolve_head_sha(url: str) -> str:
    out = subprocess.check_output(["git", "ls-remote", url, "HEAD"], text=True).strip()
    if not out:
        raise RuntimeError(f"Could not resolve HEAD SHA for {url}")
    return out.split()[0]


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    grok_path = repo_root / ".grok-plugin" / "marketplace.json"
    catalog = json.loads(grok_path.read_text(encoding="utf-8"))
    changed = 0
    for plugin in catalog.get("plugins", []):
        source = plugin["source"]
        sha = resolve_head_sha(source["url"])
        if source.get("sha") != sha:
            print(f"Updated {plugin['name']}: {source.get('sha', '<none>')[:10]} -> {sha[:10]}")
            source["sha"] = sha
            changed += 1
    if changed:
        grok_path.write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")
    print(f"Checked {len(catalog.get('plugins', []))} plugins ({changed} updated).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
