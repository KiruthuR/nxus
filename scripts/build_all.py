"""Regenerate the public site in the required order.

The data pages must be built before the Field chrome; the primary Field pages
and research pages are written after the chrome pass. No external dependency
is needed beyond the Python standard library.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    "build_lens.py",
    "build_site.py",
    "fieldify.py",
    "build_field_pages.py",
    "build_treatise.py",
    "build_experience.py",
    "build_system_explorer.py",
    "build_assessment.py",
]


def main() -> int:
    for name in SCRIPTS:
        print(f"\n== {name} ==")
        subprocess.run([sys.executable, str(ROOT / "scripts" / name)], cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
