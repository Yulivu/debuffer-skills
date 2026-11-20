#!/usr/bin/env python3
"""Validate local Pro6000 connection configuration without printing values."""

from __future__ import annotations

import argparse
import os
import stat
from pathlib import Path


REQUIRED = (
    "PRO6000_HOST",
    "PRO6000_PORT",
    "PRO6000_USER",
    "PRO6000_IDENTITY_FILE",
)
NETWORK = ("PRO6000_PHYSICAL_INTERFACE", "PRO6000_PHYSICAL_SOURCE_IP")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--require-network", action="store_true")
    args = parser.parse_args()
    missing = [name for name in REQUIRED if not os.environ.get(name)]
    if args.require_network:
        missing.extend(name for name in NETWORK if not os.environ.get(name))

    identity_value = os.environ.get("PRO6000_IDENTITY_FILE")
    key_error = None
    if identity_value:
        identity = Path(identity_value).expanduser()
        if not identity.is_file():
            key_error = "PRO6000_IDENTITY_FILE does not point to a file"
        elif os.name != "nt":
            mode = stat.S_IMODE(identity.stat().st_mode)
            if mode & 0o077:
                key_error = "identity file must not be group/world accessible"

    if missing:
        print("missing configuration fields: " + ", ".join(sorted(set(missing))))
    if key_error:
        print("identity error: " + key_error)
    if missing or key_error:
        return 1
    print("Pro6000 local configuration OK (values not printed)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
