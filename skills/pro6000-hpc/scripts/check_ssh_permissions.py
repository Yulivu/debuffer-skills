#!/usr/bin/env python3
"""Fail closed on unsafe SSH authorization permissions without changing them."""

from __future__ import annotations

import argparse
import os
import stat
from pathlib import Path


def _mode_text(mode: int) -> str:
    return f"{stat.S_IMODE(mode):03o}"


def _describe(path: Path, result: os.stat_result) -> str:
    return f"{path}: mode={_mode_text(result.st_mode)} owner={result.st_uid}"


def check_ssh_permissions(home: Path) -> list[str]:
    """Return permission issues for the current account's SSH authorization."""
    expected_uid = os.geteuid()
    errors: list[str] = []

    try:
        home_stat = home.lstat()
    except FileNotFoundError:
        return [f"{home}: home directory does not exist"]

    if not stat.S_ISDIR(home_stat.st_mode):
        errors.append(f"{home}: home path is not a directory")
    else:
        if home_stat.st_uid != expected_uid:
            errors.append(
                _describe(home, home_stat)
                + f"; expected owner={expected_uid}"
            )
        if stat.S_IMODE(home_stat.st_mode) & 0o022:
            errors.append(
                _describe(home, home_stat)
                + "; home directory must not be group/world writable"
            )

    ssh_dir = home / ".ssh"
    try:
        ssh_stat = ssh_dir.lstat()
    except FileNotFoundError:
        errors.append(f"{ssh_dir}: .ssh directory does not exist")
        return errors

    if stat.S_ISLNK(ssh_stat.st_mode):
        errors.append(f"{ssh_dir}: .ssh must not be a symbolic link")
    elif not stat.S_ISDIR(ssh_stat.st_mode):
        errors.append(f"{ssh_dir}: .ssh path is not a directory")
    else:
        if stat.S_IMODE(ssh_stat.st_mode) != 0o700:
            errors.append(
                _describe(ssh_dir, ssh_stat)
                + "; expected mode 700"
            )
        if ssh_stat.st_uid != expected_uid:
            errors.append(
                _describe(ssh_dir, ssh_stat)
                + f"; expected owner={expected_uid}"
            )

    authorized_keys = ssh_dir / "authorized_keys"
    try:
        keys_stat = authorized_keys.lstat()
    except FileNotFoundError:
        errors.append(f"{authorized_keys}: authorized_keys does not exist")
        return errors

    if stat.S_ISLNK(keys_stat.st_mode):
        errors.append(f"{authorized_keys}: authorized_keys must not be a symbolic link")
    elif not stat.S_ISREG(keys_stat.st_mode):
        errors.append(f"{authorized_keys}: authorized_keys is not a regular file")
    else:
        if stat.S_IMODE(keys_stat.st_mode) != 0o600:
            errors.append(
                _describe(authorized_keys, keys_stat)
                + "; expected mode 600"
            )
        if keys_stat.st_uid != expected_uid:
            errors.append(
                _describe(authorized_keys, keys_stat)
                + f"; expected owner={expected_uid}"
            )
        if keys_stat.st_size == 0:
            errors.append(f"{authorized_keys}: authorized_keys is empty")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--home",
        type=Path,
        default=Path.home(),
        help="account home to inspect (default: current user's home)",
    )
    args = parser.parse_args()

    if os.name == "nt":
        print("SSH permission assertions require a POSIX target")
        return 2

    errors = check_ssh_permissions(args.home.expanduser())
    if errors:
        print("SSH permission assertions FAILED (nothing changed)")
        for error in errors:
            print(f"- {error}")
        return 1

    print("SSH permission assertions OK (nothing changed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
