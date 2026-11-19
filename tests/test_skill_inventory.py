from __future__ import annotations

import json

from tools.check_skills_inventory import check_inventory


def test_inventory_and_invocation_policy() -> None:
    assert check_inventory() == []


def test_plugin_manifest_points_to_skills() -> None:
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    payload = json.loads((root / ".codex-plugin" / "plugin.json").read_text())
    assert payload["name"] == "debuffer"
    assert payload["skills"] == "./skills/"


def test_no_obsolete_installers_or_mirrors() -> None:
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    assert not (root / "skills/skills-codex").exists()
    assert not (root / "skills/skills-codex-library").exists()
    assert not (root / "tools/install_aris.sh").exists()
