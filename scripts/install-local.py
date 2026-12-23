#!/usr/bin/env python3
"""Helper to register this local marketplace and install a plugin into WorkBuddy."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

DEFAULT_WORKBUDDY_CLI = Path(
    "/Applications/WorkBuddy.app/Contents/Resources/app.asar.unpacked/cli/bin/codebuddy"
)


def run_cli(cli: Path, args: list[str], dry_run: bool) -> int:
    cmd = [str(cli), *args]
    print(f"+ {' '.join(cmd)}")
    if dry_run:
        return 0
    env = os.environ.copy()
    env.setdefault("CODEBUDDY_FORCE_LITE_WB_BUNDLE", "1")
    env.setdefault("CODEBUDDY_CONFIG_DIR", str(Path.home() / ".workbuddy"))
    proc = subprocess.run(cmd, env=env, check=False)
    return proc.returncode


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Register local workbuddy-plugins marketplace and install a plugin into WorkBuddy."
    )
    parser.add_argument("--plugin", default="xstack", help="Plugin name to install (default: xstack).")
    parser.add_argument(
        "--scope",
        choices=("user", "project", "local"),
        default="user",
        help="WorkBuddy installation scope (default: user).",
    )
    parser.add_argument("--dry-run", action="store_true", help="Print commands without executing them.")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    cli = Path(os.environ.get("WORKBUDDY_CLI_BIN", str(DEFAULT_WORKBUDDY_CLI)))
    if not cli.is_file():
        print(f"ERROR: WorkBuddy CLI not found at {cli}", file=sys.stderr)
        print("Set WORKBUDDY_CLI_BIN or install WorkBuddy desktop app first.", file=sys.stderr)
        return 1

    # Always validate first before modifying local WorkBuddy state.
    validator = repo_root / "scripts" / "validate-plugins.py"
    rc = subprocess.run([sys.executable, str(validator), "--with-workbuddy-cli"], check=False).returncode
    if rc != 0:
        return rc

    rc = run_cli(cli, ["plugin", "marketplace", "add", str(repo_root)], args.dry_run)
    if rc != 0:
        return rc

    return run_cli(
        cli,
        ["plugin", "install", f"{args.plugin}@workbuddy-plugins", "--scope", args.scope],
        args.dry_run,
    )


if __name__ == "__main__":
    raise SystemExit(main())
