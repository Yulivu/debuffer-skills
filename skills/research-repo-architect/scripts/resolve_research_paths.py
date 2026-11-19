#!/usr/bin/env python3
"""Resolve portable research workspace roots."""

from __future__ import annotations

import argparse
import json
import os
import tomllib
from pathlib import Path
from typing import Any


def load_toml(path: Path) -> dict[str, Any]:
    if not path.is_file():
        return {}
    with path.open("rb") as handle:
        payload = tomllib.load(handle)
    return payload if isinstance(payload, dict) else {}


def _expand(value: str, base: Path) -> Path:
    expanded = os.path.expandvars(os.path.expanduser(value))
    path = Path(expanded)
    return path if path.is_absolute() else (base / path)


def resolve_roots(start: Path) -> dict[str, Path]:
    start = start.resolve()
    workspace = start
    for candidate in (start, *start.parents):
        if (candidate / "research-workspace.toml").is_file():
            workspace = candidate
            break

    tracked = load_toml(workspace / "research-workspace.toml")
    local = load_toml(workspace / ".research.local.toml")
    tracked_roots = tracked.get("roots", {})
    local_roots = local.get("roots", {})

    research_root_value = os.environ.get("RESEARCH_ROOT") or local_roots.get(
        "root", tracked_roots.get("root")
    )
    research_root = (
        _expand(str(research_root_value), workspace)
        if research_root_value
        else workspace
    )

    mapping = {
        "datasets": "RESEARCH_DATA_ROOT",
        "models": "RESEARCH_MODEL_ROOT",
        "projects": "RESEARCH_PROJECTS_ROOT",
    }
    result: dict[str, Path] = {"root": research_root}
    for name, env_name in mapping.items():
        value = (
            os.environ.get(env_name)
            or local_roots.get(name)
            or tracked_roots.get(name)
        )
        result[name] = (
            _expand(str(value), workspace)
            if value
            else research_root / name
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--start",
        default=".",
        help="Path used to discover research-workspace.toml.",
    )
    parser.add_argument("--json", action="store_true", help="Print JSON.")
    args = parser.parse_args()
    roots = resolve_roots(Path(args.start))
    if args.json:
        print(json.dumps({key: str(value) for key, value in roots.items()}, indent=2))
    else:
        for key, value in roots.items():
            print(f"{key}={value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
