#!/usr/bin/env python3
"""Validate the Audienti marketplace catalogs (Codex, Claude Code, and GrokBot)."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


ALLOWED_INSTALLATION = {
    "NOT_AVAILABLE",
    "AVAILABLE",
    "INSTALLED_BY_DEFAULT",
}

ALLOWED_AUTHENTICATION = {
    "ON_INSTALL",
    "ON_USE",
}

HEX_SHA_RE = re.compile(r"^[0-9a-f]{40}$")


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)


def is_valid_git_repo_url(value: object) -> bool:
    if not isinstance(value, str) or not value:
        return False

    parsed = urlparse(value)
    if parsed.scheme != "https" or not parsed.netloc:
        return False

    return parsed.path.endswith(".git")


def validate_claude_catalog(repo_root: Path, codex_names: set[str]) -> int:
    catalog_path = repo_root / ".claude-plugin" / "marketplace.json"

    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"missing Claude Code catalog: {catalog_path}")
        return 1
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {catalog_path}: {exc}")
        return 1

    if catalog.get("name") != "audienti":
        fail("Claude Code marketplace name must be 'audienti'")
        return 1

    owner = catalog.get("owner")
    if not isinstance(owner, dict) or not isinstance(owner.get("name"), str) or not owner.get("name"):
        fail("Claude Code marketplace owner.name must be a non-empty string")
        return 1

    plugins = catalog.get("plugins")
    if not isinstance(plugins, list):
        fail("Claude Code marketplace plugins must be an array")
        return 1

    seen_names: set[str] = set()

    for index, plugin in enumerate(plugins):
        if not isinstance(plugin, dict):
            fail(f"claude plugins[{index}] must be an object")
            return 1

        name = plugin.get("name")
        if not isinstance(name, str) or not name:
            fail(f"claude plugins[{index}].name must be a non-empty string")
            return 1

        if name in seen_names:
            fail(f"duplicate Claude Code plugin entry: {name}")
            return 1
        seen_names.add(name)

        source = plugin.get("source")
        if isinstance(source, str):
            if not source:
                fail(f"{name}: source path must be non-empty")
                return 1
        elif isinstance(source, dict):
            kind = source.get("source")
            if kind == "github":
                repo = source.get("repo")
                if (
                    not isinstance(repo, str)
                    or repo.count("/") != 1
                    or not all(part for part in repo.split("/"))
                ):
                    fail(f"{name}: source.repo must be an 'owner/repo' string")
                    return 1
            elif kind in {"git", "url"}:
                if not is_valid_git_repo_url(source.get("url")):
                    fail(f"{name}: source.url must be an absolute https git repository URL ending in .git")
                    return 1
            else:
                fail(f"{name}: source.source must be 'github', 'git', or 'url'")
                return 1
        else:
            fail(f"{name}: source must be a path string or source object")
            return 1

        description = plugin.get("description")
        if not isinstance(description, str) or not description.strip():
            fail(f"{name}: description must be a non-empty string")
            return 1

    if seen_names != codex_names:
        extra = sorted(seen_names - codex_names)
        missing = sorted(codex_names - seen_names)
        fail(f"Claude Code vs Codex catalog mismatch: extra={extra}, missing={missing}")
        return 1

    print(f"Claude Code catalog valid: {catalog_path}")
    print(f"Claude Code plugin entries: {len(plugins)}")
    return 0


def validate_grok_catalog(repo_root: Path, codex_names: set[str]) -> int:
    catalog_path = repo_root / ".grok-plugin" / "marketplace.json"

    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"missing GrokBot catalog: {catalog_path}")
        return 1
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {catalog_path}: {exc}")
        return 1

    if catalog.get("name") != "audienti":
        fail("GrokBot marketplace name must be 'audienti'")
        return 1

    owner = catalog.get("owner")
    if not isinstance(owner, dict) or not isinstance(owner.get("name"), str) or not owner.get("name"):
        fail("GrokBot marketplace owner.name must be a non-empty string")
        return 1

    plugins = catalog.get("plugins")
    if not isinstance(plugins, list):
        fail("GrokBot marketplace plugins must be an array")
        return 1

    seen_names: set[str] = set()

    for index, plugin in enumerate(plugins):
        if not isinstance(plugin, dict):
            fail(f"grok plugins[{index}] must be an object")
            return 1

        name = plugin.get("name")
        if not isinstance(name, str) or not name:
            fail(f"grok plugins[{index}].name must be a non-empty string")
            return 1

        if name in seen_names:
            fail(f"duplicate GrokBot plugin entry: {name}")
            return 1
        seen_names.add(name)

        source = plugin.get("source")
        if not isinstance(source, dict):
            fail(f"{name}: grok source must be an object")
            return 1
        if source.get("source") != "url":
            fail(f"{name}: grok source.source must be 'url'")
            return 1
        if not is_valid_git_repo_url(source.get("url")):
            fail(f"{name}: grok source.url must be an absolute https git repository URL ending in .git")
            return 1
        sha = source.get("sha")
        if not isinstance(sha, str) or not HEX_SHA_RE.match(sha):
            fail(f"{name}: grok source.sha must be a 40-character lowercase hex commit SHA")
            return 1

        description = plugin.get("description")
        if not isinstance(description, str) or not description.strip():
            fail(f"{name}: grok description must be a non-empty string")
            return 1

        category = plugin.get("category")
        if not isinstance(category, str) or not category.strip():
            fail(f"{name}: grok category must be a non-empty string")
            return 1

    if seen_names != codex_names:
        extra = sorted(seen_names - codex_names)
        missing = sorted(codex_names - seen_names)
        fail(f"GrokBot vs Codex catalog mismatch: extra={extra}, missing={missing}")
        return 1

    print(f"GrokBot catalog valid: {catalog_path}")
    print(f"GrokBot plugin entries: {len(plugins)}")
    return 0


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    marketplace_path = repo_root / ".agents" / "plugins" / "marketplace.json"

    try:
        marketplace = json.loads(marketplace_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"missing marketplace file: {marketplace_path}")
        return 1
    except json.JSONDecodeError as exc:
        fail(f"invalid JSON in {marketplace_path}: {exc}")
        return 1

    if marketplace.get("name") != "audienti":
        fail("marketplace name must be 'audienti'")
        return 1

    interface = marketplace.get("interface")
    if not isinstance(interface, dict) or not isinstance(interface.get("displayName"), str):
        fail("interface.displayName must be a string")
        return 1

    plugins = marketplace.get("plugins")
    if not isinstance(plugins, list):
        fail("plugins must be an array")
        return 1

    seen_names: set[str] = set()

    for index, plugin in enumerate(plugins):
        if not isinstance(plugin, dict):
            fail(f"plugins[{index}] must be an object")
            return 1

        name = plugin.get("name")
        if not isinstance(name, str) or not name:
            fail(f"plugins[{index}].name must be a non-empty string")
            return 1

        if name in seen_names:
            fail(f"duplicate plugin entry: {name}")
            return 1
        seen_names.add(name)

        source = plugin.get("source")
        if not isinstance(source, dict):
            fail(f"{name}: source must be an object")
            return 1
        if source.get("source") != "url":
            fail(f"{name}: source.source must be 'url'")
            return 1
        if not is_valid_git_repo_url(source.get("url")):
            fail(f"{name}: source.url must be an absolute https git repository URL ending in .git")
            return 1

        policy = plugin.get("policy")
        if not isinstance(policy, dict):
            fail(f"{name}: policy must be an object")
            return 1
        if policy.get("installation") not in ALLOWED_INSTALLATION:
            fail(f"{name}: invalid policy.installation value")
            return 1
        if policy.get("authentication") not in ALLOWED_AUTHENTICATION:
            fail(f"{name}: invalid policy.authentication value")
            return 1

        category = plugin.get("category")
        if not isinstance(category, str) or not category.strip():
            fail(f"{name}: category must be a non-empty string")
            return 1

    print(f"Marketplace valid: {marketplace_path}")
    print(f"Plugin entries: {len(plugins)}")
    if validate_claude_catalog(repo_root, seen_names) != 0:
        return 1
    return validate_grok_catalog(repo_root, seen_names)


if __name__ == "__main__":
    raise SystemExit(main())
