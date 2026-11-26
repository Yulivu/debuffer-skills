from __future__ import annotations

import os
import stat
import subprocess
import sys
from pathlib import Path

import pytest
import yaml


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "pro6000-hpc"
AUTH_SAFETY = SKILL / "references" / "auth-change-safety.md"
STORAGE = SKILL / "references" / "storage-and-shared-assets.md"
REMOTE_RUNBOOK = SKILL / "references" / "remote-runbook.md"
GPU_RUNTIME = SKILL / "references" / "gpu-and-runtime.md"
NIGHT_GPU = SKILL / "references" / "night-gpu-window.md"


def test_pro6000_core_paths_and_constraints() -> None:
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    storage = STORAGE.read_text(encoding="utf-8")
    runbook = REMOTE_RUNBOOK.read_text(encoding="utf-8")
    gpu_runtime = GPU_RUNTIME.read_text(encoding="utf-8")
    night_gpu = NIGHT_GPU.read_text(encoding="utf-8")

    assert "$HOME/Yuli/projects/<project>" in text
    assert "/data/yuli/projects/<project>" in text
    assert "/data/yuli/datasets" in text
    assert "/data/yuli/models" in text
    assert "PROJECTS.yaml" in text
    assert "WORKSPACE_MIGRATION.md" in text
    assert "TPAMI_IPAD" in text
    assert "/data/yuli/raw_data" in text
    assert "/data/yuli/weights" in text
    assert "compatibility" in text
    assert "Do not assume Pro6000 is connected to GitHub" in text

    assert "RAW_DATA" not in text
    assert "SHARED_WEIGHTS" not in text
    assert "/data/yuli/datasets/<dataset-id>/<revision>/" in storage
    assert "/data/yuli/models/<model-id>/<revision>/" in storage
    assert "/data/yuli/weights" in storage
    assert "/data/yuli/raw_data" in storage
    assert "compatibility alias" in storage
    assert "do not use them for new" in text
    assert "$HOME/Yuli/PROJECTS.yaml" in runbook
    assert 'readlink -f "$CODE_ROOT"' in runbook
    assert 'readlink -f "$PROJECT_DATA"' in runbook
    assert "git pull --ff-only" not in runbook
    assert "$HOME/yuli/<project>" not in text
    assert "uppercase `Yuli`" in text
    assert "Australia/Perth" in text
    assert "07:00 through next-day 01:00" in text
    assert "01:00 through 06:59" in text
    assert "GPU2/3 tasks must stop by 06:50" in text
    assert "scripts/check_gpu_capacity.sh" in text
    assert "scripts/run_night_gpu.sh" in text
    assert "references/night-gpu-window.md" in text
    assert "GPU2 and GPU3 are forbidden" not in text
    assert "GPU2 and GPU3 are forbidden" not in gpu_runtime
    assert "07:00 through next-day 01:00" in gpu_runtime
    assert "01:00 through 06:59" in gpu_runtime
    assert "10-15%" in text
    assert "fake occupancy" in text
    assert "Do not use dummy CUDA allocations" in night_gpu
    assert "run_night_gpu.sh" in runbook
    assert "Do not shut down the shared Pro6000 machine" in text


def test_pro6000_authentication_change_hard_stop() -> None:
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    safety = AUTH_SAFETY.read_text(encoding="utf-8")

    assert "Authentication Hard Stop" in text
    assert "Asset migration and authentication changes are separate tasks" in text
    assert "only one shared login credential set" in text
    assert "current primary SSH session and a second independent SSH session" in text
    assert "scripts/check_ssh_permissions.py" in text
    assert "Do not run `chmod`, `chown`, `rm`, or `mv`" in text
    assert "references/auth-change-safety.md" in text
    assert "No second independent channel means no authentication change" in text
    assert text.index("Authentication Hard Stop") < text.index("## Activation")

    for required in (
        "Permission Assertions Only",
        "Two Independent Channels",
        "Temporary Key State Machine",
        "Separate Temporary-Key Removal",
        "Mandatory Abort Conditions",
        "Forbidden Cleanup Patterns",
        "SSH_LOCKOUT Recovery",
        "`authorized_keys` is the account-level login allowlist",
        "Never\nreboot",
        "grep -v \"$EMPTY_VARIABLE\"",
        "grep -v \"$marker\"",
        "rm -f ...",
        "mode `0400`",
        "primary-key login fails before temporary-key removal",
        "primary-key verification fails after temporary-key removal",
        "`StrictModes` rejects an otherwise valid key",
        "os.replace",
        "read-only backup",
    ):
        assert required in safety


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
    assert "auth changes" in policy["interface"]["short_description"]
    assert "Yuli" in policy["interface"]["short_description"]
    assert "canonical" in policy["interface"]["short_description"]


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


def test_pro6000_night_gpu_helpers_are_present_and_safe() -> None:
    check = SKILL / "scripts" / "check_gpu_capacity.sh"
    night = SKILL / "scripts" / "run_night_gpu.sh"

    for path in (check, night):
        assert path.is_file()
        assert os.access(path, os.X_OK)
        subprocess.run(["bash", "-n", str(path)], check=True)

    check_text = check.read_text(encoding="utf-8")
    night_text = night.read_text(encoding="utf-8")
    reference = NIGHT_GPU.read_text(encoding="utf-8")

    assert "PRO6000_GPU_HEADROOM_PCT" in check_text
    assert "utilization.gpu" in check_text
    assert "PRO6000_NIGHT_GPUS" in night_text
    assert "2|3|2,3|3,2" in night_text
    assert "Australia/Perth" in night_text
    assert "06:50" in night_text
    assert "--kill-after=120" in night_text
    assert "CUDA_VISIBLE_DEVICES" in night_text
    assert "timeout -> nice -> training command" in reference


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


def _make_ssh_home(tmp_path: Path) -> tuple[Path, Path, Path]:
    home = tmp_path / "home"
    home.mkdir()
    home.chmod(0o750)
    ssh_dir = home / ".ssh"
    ssh_dir.mkdir()
    ssh_dir.chmod(0o700)
    authorized_keys = ssh_dir / "authorized_keys"
    authorized_keys.write_text("ssh-ed25519 placeholder test\n", encoding="utf-8")
    authorized_keys.chmod(0o600)
    return home, ssh_dir, authorized_keys


def _run_permission_checker(home: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [
            sys.executable,
            str(SKILL / "scripts" / "check_ssh_permissions.py"),
            "--home",
            str(home),
        ],
        text=True,
        capture_output=True,
        check=False,
    )


@pytest.mark.skipif(os.name == "nt", reason="POSIX permission assertions")
def test_ssh_permission_checker_accepts_safe_state_without_writes(
    tmp_path: Path,
) -> None:
    home, ssh_dir, authorized_keys = _make_ssh_home(tmp_path)
    result = _run_permission_checker(home)

    assert result.returncode == 0
    assert "SSH permission assertions OK" in result.stdout
    assert stat.S_IMODE(ssh_dir.stat().st_mode) == 0o700
    assert stat.S_IMODE(authorized_keys.stat().st_mode) == 0o600


@pytest.mark.skipif(os.name == "nt", reason="POSIX permission assertions")
def test_ssh_permission_checker_fails_closed_without_chmod(tmp_path: Path) -> None:
    home, ssh_dir, authorized_keys = _make_ssh_home(tmp_path)
    ssh_dir.chmod(0o755)
    authorized_keys.chmod(0o644)

    result = _run_permission_checker(home)

    assert result.returncode == 1
    assert "SSH permission assertions FAILED (nothing changed)" in result.stdout
    assert "expected mode 700" in result.stdout
    assert "expected mode 600" in result.stdout
    assert stat.S_IMODE(ssh_dir.stat().st_mode) == 0o755
    assert stat.S_IMODE(authorized_keys.stat().st_mode) == 0o644
