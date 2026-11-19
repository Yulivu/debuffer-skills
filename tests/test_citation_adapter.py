from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_bibguard_adapter_uses_installed_engine(tmp_path: Path) -> None:
    bibguard = tmp_path / "BibGuard"
    bibguard.mkdir()
    (bibguard / "main.py").write_text(
        "import sys\n"
        "print('bibguard-called')\n"
        "assert '--config' in sys.argv\n",
        encoding="utf-8",
    )
    config = tmp_path / "bibguard.yaml"
    config.write_text("files: {}\n", encoding="utf-8")
    env = os.environ.copy()
    custom_bibguard = tmp_path / "BibGuard"
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "skills/citation-audit/scripts/run_bibguard.py"),
            "--config",
            str(config),
            "--bibguard-root",
            str(custom_bibguard),
        ],
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "bibguard-called" in result.stdout


def test_citation_policy_fails_closed_without_engine(tmp_path: Path) -> None:
    config = tmp_path / "bibguard.yaml"
    config.write_text("files: {}\n", encoding="utf-8")
    env = os.environ.copy()
    env["CODEX_HOME"] = str(tmp_path / "empty-codex")
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "skills/citation-audit/scripts/run_bibguard.py"),
            "--config",
            str(config),
        ],
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode != 0
    assert "BibGuard not found" in result.stderr
