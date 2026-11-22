from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "pro6000-hpc"


def test_pro6000_core_paths_and_constraints() -> None:
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert "/data/yuli/raw_data" in text
    assert "/data/yuli/weights" in text
    assert "/data/yuli/projects/<project>" in text
    assert "$HOME/Yuli/<project>" in text
    assert "$HOME/yuli/<project>" not in text
    assert "uppercase `Yuli`" in text
    assert "GPU0 and GPU1" in text
    assert "GPU2 and GPU3 are forbidden" in text
    assert "Do not shut down the shared Pro6000 machine" in text


def test_pro6000_explicit_trigger_metadata() -> None:
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    for cue in (
        "pro6000",
        "Pro6000",
        "Pro 6000",
        "pro6000-hpc",
        "yy_pro6000x4",
        "wml",
        "Yuli",
    ):
        assert cue in text

    policy = yaml.safe_load(
        (SKILL / "agents" / "openai.yaml").read_text(encoding="utf-8")
    )
    assert policy["policy"]["allow_implicit_invocation"] is False
    assert "pro6000" in policy["interface"]["short_description"]
    assert "pro6000-hpc" in policy["interface"]["short_description"]
    assert "Yuli" in policy["interface"]["short_description"]


def test_pro6000_skill_has_no_known_credentials() -> None:
    forbidden = (
        "yuyisz.ddns.net",
        "48844",
        "wml_ed25519",
        "SHA256:WDX9",
    )
    for path in SKILL.rglob("*"):
        if not path.is_file():
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for value in forbidden:
            assert value not in text, f"sensitive value leaked in {path}"


def test_pro6000_config_checker_does_not_print_values(tmp_path: Path) -> None:
    key = tmp_path / "identity"
    key.write_text("placeholder", encoding="utf-8")
    if os.name != "nt":
        key.chmod(0o600)
    env = os.environ.copy()
    env.update(
        {
            "PRO6000_HOST": "example.invalid",
            "PRO6000_PORT": "2222",
            "PRO6000_USER": "placeholder",
            "PRO6000_IDENTITY_FILE": str(key),
        }
    )
    result = subprocess.run(
        [
            sys.executable,
            str(SKILL / "scripts" / "check_pro6000_config.py"),
        ],
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
    assert result.returncode == 0
    assert "example.invalid" not in result.stdout
    assert "2222" not in result.stdout
    assert "placeholder" not in result.stdout
