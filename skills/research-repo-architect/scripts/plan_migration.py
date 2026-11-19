#!/usr/bin/env python3
"""Build a non-destructive migration plan from a workspace inventory."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def proposed_destination(item: dict) -> tuple[str, str]:
    path = item["path"]
    lower = path.lower()
    suffix = Path(path).suffix.lower()
    if any(token in lower for token in ("checkpoint", "ckpt", "adapter")):
        return "project-local checkpoints", "trained outputs are project assets"
    if any(token in lower for token in ("dataset", "data/raw", "corpus")):
        return "workspace datasets registry", "shared downloadable data"
    if any(token in lower for token in ("model", "weights")):
        return "workspace models registry", "public pretrained weights"
    if suffix in {".md", ".txt"}:
        return "docs/project or docs/evidence", "human research memory"
    return "review manually", "insufficient evidence for safe classification"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", help="workspace-inventory.json")
    parser.add_argument("--out", default="migration-plan.md")
    args = parser.parse_args()
    payload = json.loads(Path(args.inventory).read_text(encoding="utf-8"))

    rows = []
    for root in payload.get("roots", []):
        for asset in root.get("assets", []):
            destination, reason = proposed_destination(asset)
            rows.append(
                {
                    "current": asset["path"],
                    "bytes": asset.get("bytes", 0),
                    "destination": destination,
                    "reason": reason,
                    "risk": "review required",
                    "rollback": "retain original path",
                }
            )

    lines = [
        "# Research Migration Plan",
        "",
        "No action has been executed.",
        "",
        "| Current | Bytes | Proposed destination | Reason | Risk | Rollback |",
        "|---|---:|---|---|---|---|",
    ]
    for row in rows:
        lines.append(
            "| {current} | {bytes} | {destination} | {reason} | {risk} | {rollback} |".format(
                **row
            )
        )
    lines.extend(
        [
            "",
            "## Approval Gate",
            "",
            "The user must approve each destructive or cross-root operation. "
            "Unknown assets remain in place.",
        ]
    )
    output = Path(args.out)
    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(output.resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
