from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "research-repo-architect" / "scripts"


def run_script(name: str, *args: str, cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS / name), *args],
        cwd=cwd,
        text=True,
        capture_output=True,
        check=False,
    )


def test_scaffold_lite_and_standard_are_idempotent(tmp_path: Path) -> None:
    root = tmp_path / "Research" / "projects"
    for name, level in (("lite", "lite"), ("standard", "standard")):
        result = run_script(
            "scaffold_research_project.py",
            name,
            "--root",
            str(root),
            "--level",
            level,
            "--package",
            f"{name}_pkg",
            cwd=tmp_path,
        )
        assert result.returncode == 0, result.stderr
        assert (root / name / "research-project.toml").is_file()
        assert (root / name / "src" / f"{name}_pkg" / "__init__.py").is_file()
        second = run_script(
            "scaffold_research_project.py",
            name,
            "--root",
            str(root),
            "--level",
            level,
            cwd=tmp_path,
        )
        assert second.returncode == 0
        assert "keep" in second.stdout
    assert (
        root / "standard" / "experiments" / "suites" / "current_repro.yaml"
    ).is_file()


def test_resolve_paths_uses_environment(tmp_path: Path) -> None:
    workspace = tmp_path / "Research"
    workspace.mkdir()
    (workspace / "research-workspace.toml").write_text(
        '[roots]\nroot = "."\ndatasets = "datasets"\nmodels = "models"\nprojects = "projects"\n',
        encoding="utf-8",
    )
    env = os.environ.copy()
    env["RESEARCH_DATA_ROOT"] = str(tmp_path / "shared-data")
    result = subprocess.run(
        [
            sys.executable,
            str(SCRIPTS / "resolve_research_paths.py"),
            "--start",
            str(workspace),
            "--json",
        ],
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0
    payload = json.loads(result.stdout)
    assert payload["datasets"] == str(tmp_path / "shared-data")
    assert payload["models"].endswith("models")


def test_portable_path_checker_blocks_absolute_paths(tmp_path: Path) -> None:
    bad = tmp_path / "bad.py"
    bad.write_text('DATA = "C:/private/data"\n', encoding="utf-8")
    result = run_script("check_portable_paths.py", str(tmp_path), cwd=tmp_path)
    assert result.returncode == 1
    assert "windows-drive" in result.stdout


def test_inventory_is_read_only_and_explicit(tmp_path: Path) -> None:
    repo = tmp_path / "project"
    repo.mkdir()
    (repo / ".git").mkdir()
    (repo / "pyproject.toml").write_text("[project]\nname='x'\n")
    (repo / "weights.ckpt").write_bytes(b"unknown")
    output = tmp_path / "inventory.json"
    result = run_script(
        "inventory_workspace.py",
        "--root",
        str(tmp_path),
        "--out",
        str(output),
        cwd=tmp_path,
    )
    assert result.returncode == 0, result.stderr
    assert (repo / "weights.ckpt").is_file()
    payload = json.loads(output.read_text())
    assert payload["notice"].startswith("Read-only")
