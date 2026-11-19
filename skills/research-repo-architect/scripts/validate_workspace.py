#!/usr/bin/env python3
"""Validate research workspace and project contracts."""

from __future__ import annotations

import argparse
import subprocess
import sys
import tomllib
from pathlib import Path

from resolve_research_paths import resolve_roots


def validate_project(project: Path) -> list[str]:
    errors = []
    manifest = project / "research-project.toml"
    if not manifest.is_file():
        errors.append(f"missing research-project.toml: {project}")
        return errors
    try:
        with manifest.open("rb") as handle:
            data = tomllib.load(handle)
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return [f"invalid research-project.toml: {exc}"]
    level = data.get("project", {}).get("level")
    if level not in {"lite", "standard"}:
        errors.append(f"invalid project level: {level}")
    if not (project / "docs/project/RESEARCH_ASSETS.yaml").is_file():
        errors.append("missing docs/project/RESEARCH_ASSETS.yaml")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="Workspace or project path.")
    parser.add_argument(
        "--skip-portable-paths",
        action="store_true",
        help="Skip the tracked absolute-path scan.",
    )
    args = parser.parse_args()
    target = Path(args.path).expanduser().resolve()
    errors = []
    projects_root = resolve_roots(target)["projects"]
    if projects_root.is_dir():
        for project in sorted(projects_root.iterdir()):
            if project.is_dir():
                errors.extend(validate_project(project))
    elif (target / "research-project.toml").is_file():
        errors.extend(validate_project(target))
    else:
        errors.append("target is neither a workspace nor a research project")

    if not args.skip_portable_paths:
        checker = Path(__file__).with_name("check_portable_paths.py")
        result = subprocess.run(
            [sys.executable, str(checker), str(target)],
            text=True,
            capture_output=True,
            check=False,
        )
        if result.returncode:
            errors.append(result.stdout.strip() or result.stderr.strip())

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    print("workspace validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
