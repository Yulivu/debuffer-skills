#!/usr/bin/env python3
"""Read-only inventory of explicitly authorized research workspace roots."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


SKIP_DIRS = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    ".cache",
}
CODE_MARKERS = {
    "pyproject.toml",
    "setup.py",
    "requirements.txt",
    "environment.yml",
    "package.json",
    "Cargo.toml",
    "Project.toml",
}
PATH_PATTERN = re.compile(
    r"(?<![A-Za-z0-9])(?:[A-Za-z]:[\\/]|/Users/|/home/|/root/|/mnt/)[^\s\"']*"
)
ASSET_SUFFIXES = {
    ".pt",
    ".pth",
    ".ckpt",
    ".safetensors",
    ".bin",
    ".h5",
    ".parquet",
    ".arrow",
    ".npy",
    ".npz",
}


def fingerprint(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def walk(root: Path, max_depth: int) -> Iterable[tuple[Path, list[str], list[str]]]:
    root_depth = len(root.parts)
    for current, dirs, files in os.walk(root, followlinks=False):
        path = Path(current)
        if len(path.parts) - root_depth >= max_depth:
            dirs[:] = []
        dirs[:] = [name for name in dirs if name not in SKIP_DIRS]
        yield path, dirs, files


def inspect_root(root: Path, max_depth: int, hash_assets: bool) -> dict:
    git_repos = []
    code_roots = []
    assets = []
    references = []
    for current, dirs, files in walk(root, max_depth):
        if ".git" in dirs:
            git_repos.append(str(current.relative_to(root)))
        if any(name in CODE_MARKERS for name in files):
            code_roots.append(str(current.relative_to(root)))

        for name in files:
            path = current / name
            try:
                size = path.stat().st_size
            except OSError:
                continue
            if path.suffix.lower() in ASSET_SUFFIXES or size >= 100 * 1024 * 1024:
                item = {
                    "path": str(path.relative_to(root)),
                    "bytes": size,
                    "class": "unknown",
                }
                if hash_assets and size <= 512 * 1024 * 1024:
                    item["sha256"] = fingerprint(path)
                assets.append(item)

            if path.suffix.lower() in {".py", ".sh", ".ps1", ".toml", ".yaml", ".yml"}:
                if size > 2 * 1024 * 1024:
                    continue
                try:
                    text = path.read_text(encoding="utf-8", errors="ignore")
                except OSError:
                    continue
                for line_number, line in enumerate(text.splitlines(), 1):
                    if match := PATH_PATTERN.search(line):
                        references.append(
                            {
                                "path": str(path.relative_to(root)),
                                "line": line_number,
                                "value": match.group(0),
                            }
                        )

    return {
        "root": str(root),
        "git_repositories": sorted(set(git_repos)),
        "code_roots": sorted(set(code_roots)),
        "assets": assets,
        "external_path_references": references,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        action="append",
        required=True,
        help="Authorized root to scan. Repeat for multiple roots.",
    )
    parser.add_argument("--max-depth", type=int, default=8)
    parser.add_argument("--hash-assets", action="store_true")
    parser.add_argument("--out", default="workspace-inventory.json")
    args = parser.parse_args()

    roots = [Path(value).expanduser().resolve() for value in args.root]
    missing = [str(root) for root in roots if not root.is_dir()]
    if missing:
        parser.error("missing authorized roots: " + ", ".join(missing))

    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "authorized_roots": [str(root) for root in roots],
        "roots": [
            inspect_root(root, args.max_depth, args.hash_assets) for root in roots
        ],
        "notice": (
            "Read-only inventory. Unknown assets are retained. "
            "No move or delete action was performed."
        ),
    }
    output = Path(args.out)
    output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(output.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
