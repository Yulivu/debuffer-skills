#!/usr/bin/env python3
"""Scaffold an idempotent Lite or Standard academic research project."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if not slug:
        raise ValueError("project name must contain a letter or digit")
    return slug


def package_name(value: str) -> str:
    package = re.sub(r"[^a-z0-9_]+", "_", value.lower()).strip("_")
    if not package or package[0].isdigit():
        raise ValueError("package name must start with a letter")
    return package


def write_new(path: Path, content: str, dry_run: bool) -> None:
    if path.exists():
        print(f"keep {path}")
        return
    print(f"create {path}")
    if not dry_run:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content.rstrip() + "\n", encoding="utf-8")


def project_manifest(slug: str, title: str, level: str) -> str:
    return f"""
[project]
slug = "{slug}"
title = "{title}"
level = "{level}"

[resources]
datasets = []
models = []

[paths]
local_assets = "assets/local"
"""


def assets_ledger(slug: str) -> str:
    return f"""
# Research Assets

assets: []
# - id: <stable-id>
#   project: {slug}
#   path: <project-relative-or-logical-locator>
#   bytes: <integer>
#   source: <source>
#   revision: <revision-or-empty>
#   checksum: <checksum-or-empty>
#   recovery_method: <method>
#   class: redownloadable | regenerable | expensive_regenerable | irreplaceable | unknown
#   evidence: <why this classification is justified>
#   git_policy: track | ignore
#   backup_policy: none | local | external | archive
#   related_runs: []
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Project name.")
    parser.add_argument("--title", default=None, help="Human-facing title.")
    parser.add_argument("--root", default=".", help="Projects root.")
    parser.add_argument("--level", choices=("lite", "standard"), default="lite")
    parser.add_argument("--package", default=None, help="Python package name.")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    slug = slugify(args.name)
    title = args.title or args.name
    root = Path(args.root).expanduser().resolve()
    project = root / slug
    manifest = project_manifest(slug, title, args.level)

    common = {
        "research-project.toml": manifest,
        "README.md": f"# {title}\n\nAcademic research project.",
        "PROJECT_STATUS.md": f"# Project Status\n\nProject: {title}\nPhase: setup\n",
        "docs/project/PROJECT_BRIEF.md": f"# {title}\n\n## Problem\n\n## Scope\n",
        "docs/project/RESEARCH_ASSETS.yaml": assets_ledger(slug),
        "experiments/configs/README.md": "# Experiment Configs\n",
        "experiments/runs/README.md": "# Raw Runs\n\nIgnored except for this contract file.\n",
    }

    if args.level == "standard":
        common.update(
            {
                "experiments/suites/current_repro.yaml": "tasks: []\n",
                "experiments/results/README.md": "# Curated Results\n",
                "docs/experiments/EXPERIMENT_LOG.md": "# Experiment Log\n",
                "docs/evidence/EVIDENCE_LEDGER.md": "# Evidence Ledger\n",
                "docs/paper/PAPER_PLAN.md": "# Paper Plan\n",
                "docs/theory/README.md": "# Theory\n",
                "docs/runbooks/README.md": "# Runbooks\n",
                "data/interim/README.md": "# Interim Data\n",
                "data/processed/README.md": "# Processed Data\n",
                "data/annotations/README.md": "# Annotations\n",
            }
        )

    if args.package:
        pkg = package_name(args.package)
        common[f"src/{pkg}/__init__.py"] = ""

    for relative, content in common.items():
        write_new(project / relative, content, args.dry_run)

    print(f"project={project}")
    print(f"level={args.level}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
