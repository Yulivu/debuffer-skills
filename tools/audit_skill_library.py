#!/usr/bin/env python3
"""Report academic skill size, scope, and stale-pattern signals."""

from __future__ import annotations

import argparse
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
PATTERNS = {
    "automatic review loop": re.compile(
        r"auto-review-loop|review until it passes", re.I
    ),
    "provider model id": re.compile(
        r"\b(?:gpt-\d|claude-|gemini-|minimax-|gpt-6|gpt-5)", re.I
    ),
    "machine-specific path": re.compile(
        r"(?<![A-Za-z0-9])(?:[A-Za-z]:[\\/]|/Users/|/home/|/root/|/mnt/)"
    ),
    "drawing skill dependency": re.compile(
        r"paper-visualization|paper-illustration|mermaid-diagram|figure-spec",
        re.I,
    ),
    "patent skill dependency": re.compile(r"patent-pipeline|patent-review", re.I),
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--stdout", action="store_true")
    args = parser.parse_args()
    rows = []
    signals = {name: [] for name in PATTERNS}
    for path in sorted(SKILLS.glob("*/SKILL.md")):
        text = path.read_text(encoding="utf-8")
        rows.append((path.parent.name, len(text.splitlines())))
        for name, pattern in PATTERNS.items():
            if pattern.search(text):
                signals[name].append(path.parent.name)
    lines = [
        "# Academic Skill Library Audit",
        "",
        f"Active skills: {len(rows)}",
        f"Over 300 lines: {sum(lines > 300 for _, lines in rows)}",
        f"Over 500 lines: {sum(lines > 500 for _, lines in rows)}",
        "",
        "## Largest Skills",
        "",
    ]
    lines.extend(
        f"- `{name}`: {count} lines"
        for name, count in sorted(rows, key=lambda x: x[1], reverse=True)[:10]
    )
    lines.extend(["", "## Stale Signals", ""])
    for name, files in signals.items():
        lines.append(f"- {name}: {len(files)}")
        lines.extend(f"  - `{file}`" for file in files[:10])
    report = "\n".join(lines) + "\n"
    if args.stdout:
        print(report, end="")
    else:
        output = ROOT / "docs" / "SKILL_LIBRARY_AUDIT.md"
        output.write_text(report, encoding="utf-8")
        print(output)
    return 1 if any(signals.values()) else 0


if __name__ == "__main__":
    raise SystemExit(main())
