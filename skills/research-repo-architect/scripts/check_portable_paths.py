#!/usr/bin/env python3
"""Find machine-specific absolute paths in tracked research files."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


PATTERNS = {
    "windows-drive": re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:[\\/][^\s\"']*"),
    "mac-user-home": re.compile(r"/Users/[^/\s\"']+"),
    "linux-user-home": re.compile(r"/home/[^/\s\"']+"),
    "root-home": re.compile(r"/root(?:/|\b)"),
    "mounted-volume": re.compile(r"/mnt/[^/\s\"']+"),
}
SKIP_PARTS = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    "node_modules",
    ".debuffer_local",
    "tests",
}
TEXT_SUFFIXES = {
    ".py",
    ".js",
    ".ts",
    ".sh",
    ".ps1",
    ".toml",
    ".yaml",
    ".yml",
    ".json",
    ".tex",
    ".cfg",
    ".ini",
    ".txt",
}
SKIP_FILES = {
    "check_portable_paths.py",
    "inventory_workspace.py",
    "audit_skill_library.py",
}


def iter_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        if path.name in SKIP_FILES:
            continue
        if any(part in SKIP_PARTS for part in path.parts):
            continue
        yield path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="Repository or workspace path.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    root = Path(args.path).expanduser().resolve()
    if not root.exists():
        parser.error(f"path does not exist: {root}")

    findings = []
    for path in iter_files(root):
        try:
            lines = path.read_text(encoding="utf-8", errors="strict").splitlines()
        except UnicodeDecodeError:
            continue
        for number, line in enumerate(lines, 1):
            for label, pattern in PATTERNS.items():
                for match in pattern.finditer(line):
                    findings.append(
                        {
                            "file": str(path.relative_to(root)),
                            "line": number,
                            "kind": label,
                            "value": match.group(0),
                        }
                    )

    if args.json:
        import json

        print(json.dumps(findings, indent=2))
    else:
        for finding in findings:
            print(
                f"{finding['file']}:{finding['line']}: "
                f"{finding['kind']}: {finding['value']}"
            )
        print(f"findings={len(findings)}")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
