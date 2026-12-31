#!/usr/bin/env python3
"""Backwards-compatible entry point to regenerate assets/profile.svg (or all assets)."""

import sys
import pathlib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import generate_assets  # noqa: E402


if __name__ == "__main__":
    if len(sys.argv) == 1:
        sys.argv.extend(["--only", "profile"])
    generate_assets.main()
