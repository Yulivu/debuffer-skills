#!/usr/bin/env python3
"""Validate the canonical academic skill inventory."""

from __future__ import annotations

import re
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
EXPECTED = {
    "anonymous-code-package",
    "autodl-hpc",
    "citation-audit",
    "experiment-audit",
    "experiment-plan",
    "experiment-runner",
    "experiment-writeup-audit",
    "grant-proposal",
    "idea-discovery",
    "method-paper-gate",
    "novelty-check",
    "paper-claim-audit",
    "paper-math-consistency-audit",
    "paper-package-overleaf",
    "paper-plan",
    "paper-workspace",
    "paper-writing",
    "pro6000-hpc",
    "proof-theory",
    "rebuttal-resubmit",
    "research-blueprint",
    "research-lit",
    "research-pipeline",
    "research-refine",
    "research-repo-architect",
    "research-review",
    "research-wiki",
    "result-to-claim",
}
IMPLICIT = {
    "paper-writing",
    "research-lit",
    "research-pipeline",
    "research-repo-architect",
    "research-review",
}


def parse_frontmatter(path: Path) -> tuple[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        raise ValueError("missing YAML frontmatter")
    payload = yaml.safe_load(match.group(1))
    if not isinstance(payload, dict):
        raise ValueError("frontmatter must be a mapping")
    name = payload.get("name")
    description = payload.get("description")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("missing name")
    if not isinstance(description, str) or not description.strip():
        raise ValueError("missing description")
    return name, description


def check_inventory() -> list[str]:
    errors = []
    actual = {path.parent.name for path in SKILLS.glob("*/SKILL.md")}
    if actual != EXPECTED:
        errors.append(
            f"skill inventory mismatch: missing={sorted(EXPECTED - actual)} extra={sorted(actual - EXPECTED)}"
        )
    for directory in sorted(SKILLS.iterdir()):
        if not directory.is_dir():
            continue
        skill = directory / "SKILL.md"
        if not skill.is_file():
            errors.append(f"{directory.name}: missing SKILL.md")
            continue
        try:
            name, description = parse_frontmatter(skill)
        except (ValueError, yaml.YAMLError) as exc:
            errors.append(f"{directory.name}: {exc}")
            continue
        if name != directory.name:
            errors.append(f"{directory.name}: frontmatter name is {name}")
        if len(description) > 700:
            errors.append(f"{directory.name}: description is too long")
        policy = directory / "agents" / "openai.yaml"
        implicit = True
        if policy.is_file():
            payload = yaml.safe_load(policy.read_text(encoding="utf-8")) or {}
            implicit = payload.get("policy", {}).get("allow_implicit_invocation", True)
        if bool(implicit) != (directory.name in IMPLICIT):
            errors.append(f"{directory.name}: implicit invocation policy mismatch")
    return errors


def main() -> int:
    errors = check_inventory()
    if errors:
        print("Skill inventory drift detected:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Skill inventory OK: {len(EXPECTED)} canonical, {len(IMPLICIT)} implicit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
