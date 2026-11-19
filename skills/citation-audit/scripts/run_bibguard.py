#!/usr/bin/env python3
"""Run an installed BibGuard CLI without reimplementing citation checks."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path


def locate_bibguard(explicit: str | None) -> Path:
    candidates = []
    if explicit:
        candidates.append(Path(explicit))
    if os.environ.get("BIBGUARD_ROOT"):
        candidates.append(Path(os.environ["BIBGUARD_ROOT"]))
    if os.environ.get("CODEX_HOME"):
        candidates.append(Path(os.environ["CODEX_HOME"]) / "skills" / "BibGuard")
    else:
        candidates.append(Path.home() / ".codex" / "skills" / "BibGuard")
    for candidate in candidates:
        if (candidate / "main.py").is_file():
            return candidate.expanduser().resolve()
    raise FileNotFoundError(
        "BibGuard not found. Install it from "
        "https://github.com/thinkwee/BibGuard or set BIBGUARD_ROOT."
    )


def bibguard_python(root: Path) -> Path:
    candidates = [
        root / ".venv" / "Scripts" / "python.exe",
        root / ".venv" / "bin" / "python",
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return Path(sys.executable)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", required=True)
    parser.add_argument("--bibguard-root")
    parser.add_argument("--quick", action="store_true")
    parser.add_argument("--format")
    args = parser.parse_args()
    root = locate_bibguard(args.bibguard_root)
    command = [
        str(bibguard_python(root)),
        str(root / "main.py"),
        "--config",
        str(Path(args.config).expanduser().resolve()),
    ]
    if args.quick:
        command.append("--quick")
    if args.format:
        command.extend(["--format", args.format])
    result = subprocess.run(command, check=False)
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
